---
layout: post
title: "8 卡 RTX 6000D 跑通 DeepSeek V4.1-flash 实战教程：600 tokens/s 完整部署与优化指南"
date: 2026-12-04
author: Jason Zhang
categories: [AI, 硬件]
image: assets/images/cover-20261204-rtx6000d-deepseek-v41-flash-tutorial.webp
tags: [featured, DeepSeek, RTX6000D, vLLM, 本地化部署, 大模型推理, 性能优化, 技术教程]
slug: rtx6000d-deepseek-v41-flash-deploy-tutorial
description: >
  我们在 8 卡 RTX 6000D 服务器上完整跑通了 DeepSeek V4.1-flash，4 个人同时提问，整机综合输出超过 600 tokens/s（实测 648.8 tokens/s），24 人并发办公问答能到 1,267 tokens/s。这篇文章不讲虚的，直接公开整套硬件拓扑检查方法、Docker 与 vLLM 启动命令、核心提速参数、真实压测数据，以及正式上线前必须避开的四个坑。
faq:
  - question: "8 张 RTX 6000D 没有 NVLink，为什么拆成两套 4 卡副本反而更快？"
    answer: "实测这台机器的 8 张卡分别挂在两颗 CPU 下（GPU 0-3 在 NUMA 0，GPU 4-7 在 NUMA 1），跨 CPU 之间没有 NVLink 高速直连。如果硬把 8 张卡绑在一起算同一句话，卡与卡之间跨 CPU 来回传数据反而会拖慢速度。拆成两套独立的 4 卡副本（2 × TP4），每套只在同一颗 CPU 内部通信，前面用 vllm-router 分发请求，既避开了跨 CPU 的通信损耗，又让整台机器变成两条并行的快车道。"
  - question: "DeepSeek V4.1-flash 的 600+ tokens/s 是怎么测出来的？"
    answer: "在两套 4 卡副本架构下，我们直连机房服务器、绕开所有本地代理进行实测。单人长回答速度在 234 到 294 tokens/s 之间；4 个人同时提问时，算上等待首字的时间，整机综合输出达到 648.8 tokens/s（单路中位数 188.8 tokens/s）；24 个人同时做日常办公问答时，整机综合输出进一步达到 1,267.0 tokens/s。"
  - question: "128K 上下文的双副本方案，和 1M 超长上下文方案该怎么选？"
    answer: "如果团队以日常问答、常规写代码为主，追求单人最快的出字手感（230 到 294 tokens/s），选本文的两套 4 卡副本方案（128K 上下文）最合适；如果团队经常用编码助手读整个大型代码库，或者需要一次丢进十几万字的长文档，建议换成 8 卡联合的 1M 上下文方案（TP4/DP2/EP8），单人速度会降到 105 tokens/s 左右，但 256K 长文档精准检索准确率 100%，40 路并发依然非常稳。"
---

大家好，我是 Jason。

前两天写了篇文章，聊了聊本地买机器跑大模型这笔账，后台不少朋友来问：数字看着确实不错，但具体怎么装、参数怎么配、为什么能跑到 600 tokens/s，能不能把过程摊开讲清楚？

我们今天把在 8 卡 RTX 6000D 机器上跑通 DeepSeek V4.1-flash 的整套部署方式、优化思路、实测过程和踩过的坑整理成一份技术教程，彻底公开。

先交代一下这台机器跑出来的成绩：4 个人同时提问，算上大家等第一个字的时间，整台机器的综合输出超过 **600 tokens/s**（实测 **648.8 tokens/s**）；24 个人同时做日常办公问答，整机综合输出能到 **1,267 tokens/s**。如果你手里正好有同款 8 卡服务器，或者正在评估本地化部署，跟着下面的步骤走一遍，就能把这套服务稳稳跑起来。

<!-- baoyu-skill cover prompt: 2.35:1宽银幕高端工业金属质感产品摄影与硬核GPU硬件美学，深枪灰拉丝钛金属与精雕CNC阳极氧化铝合金材质，微距金属散热鳍片纹理，冷冽精准的棚拍轮廓光，高对比度顶级工作站与旗舰GPU工业摄影大片质感。画面中下方整齐排列着八张充满力量感的哑光枪灰与拉丝银色服务器级GPU显卡阵列，清晰分为左右两组各四张的对称布局，中间留出克制的金属间距凸显双路四卡架构，金属外壳带有精密散热格栅、细微紫铜导热纹理以及极克制的翡翠绿微光状态灯；画面上方留出开阔干净的深石板灰拉丝金属负空间。顶部居中排印清晰端正的银白金属质感无衬线简体中文大标题：八卡部署实战教程。底部居中排印较小号克制银灰辅助简体中文：部署参数与提速方法全公开。禁止任何品牌Logo、英文杂字、水印、引号冒号与阿拉伯数字，画面中所有汉字水平端正、笔画清晰锐利无变形。 --ar 21:9 -->

![八卡部署实战教程](/assets/images/cover-20261204-rtx6000d-deepseek-v41-flash-tutorial.webp)

---

### 一、动手之前，先看清手里的牌

部署大模型跟装修房子一样，动工前得先把承重墙摸清楚。很多时候机器跑得慢，不是显卡不行，而是部署方式跟硬件结构拧着来。

先看一下我们这台服务器的实际配置（整机型号为 **宝德 PowerLeader PR6930E** 6U 8 卡服务器）：

* **显卡**：8 张 NVIDIA RTX 6000D（Blackwell 架构合规版），单张显存约 84GB（实查 `85,651 MiB` GDDR7 ECC），8 张加起来约 **672GB**。单卡功耗上限 600W，走 PCIe Gen5 ×16，**没有 NVLink**。需要注意的是，RTX 6000D 采用无风扇被动散热设计，全靠服务器机箱内部的强风道吹透散热。
* **处理器与内存**：双路 Intel Xeon Platinum 8558P（一共 96 核 192 线程，分为 2 个 NUMA 节点），配了 **1TB 系统内存**。
* **硬盘与系统**：双 7TB 企业级 NVMe 固态硬盘，系统是 Ubuntu 22.04.5 LTS（内核 `6.8.0-149-generic`），NVIDIA 驱动 `610.43.02`。

![宝德 PowerLeader PR6930E 6U 8 卡服务器实物图](/assets/images/real-20261204-powerleader-pr6930e.webp)

*图：我们这次实测同款的宝德 PowerLeader PR6930E 6U 8 卡服务器（正面可见热插拔硬盘位和大风量强散热模组，图片来源：宝德新品发布资料）*

![NVIDIA RTX 6000D 无风扇被动散热服务器版单卡实物](/assets/images/real-20261204-rtx6000d-shroud.webp)

*图：NVIDIA RTX 6000D 单卡实物外观，采用香槟金全金属无风扇被动散热外壳（图片来源：快科技拆解报道）*

![NVIDIA RTX 6000D PCB 拆解，可见核心与显存](/assets/images/real-20261204-rtx6000d-pcb.webp)

*图：拆掉散热外壳后的 RTX 6000D PCB（图片来源：快科技拆解报道）*

再看我们要跑的模型——**DeepSeek V4.1-flash**。它在硬盘里占了 **476GB**（48 个 `.safetensors` 权重文件），采用 FP8 和 FP4 混合量化。它的主体是 40 层混合专家模型（MoE），一共 384 个分工不同的专家外加 1 个共享专家，每次生成文字只挑出最对口的 6 个专家干活；另外还自带了用于记忆查表的 Engram 层、用于提速吐字的 DSpark 投机解码模块，以及看图能力——这两项加速模块后面第三节会细讲。

拿到机器后，我们做的第一件事不是急着拉镜像，而是敲了一条最基础的命令，看清 8 张显卡在主板上到底是怎么连的：

```bash
nvidia-smi topo -m
```

跑出来的结果一目了然：

* `GPU 0、1、2、3` 全都挂在第一颗 CPU 下（NUMA 0），同一组 4 张卡之间走的是主板内部的直连通道（表里显示为 `PXB` 或 `NODE`），传输很快；
* `GPU 4、5、6、7` 全都挂在第二颗 CPU 下（NUMA 1），内部连接方式一模一样；
* 但 `GPU 0–3` 和 `GPU 4–7` 之间，全部显示为 `SYS`——也就是说，这两组卡之间如果要互相传数据，必须跨过两颗 CPU 之间的总线。

看到这张表，架构方案其实就定下来了。

如果没有 NVLink，硬把 8 张卡绑在一起算同一句话，每算完一层都要跨过两颗 CPU 来回传数据，通信开销会把速度明显拖下来。

这时候懂硬件的朋友可能会马上算一笔账：模型在硬盘里占 476GB，4 张卡的显存加起来才 336GB，4 张卡怎么装得下？

关键就在这台机器配了 **1TB 的系统内存**。DeepSeek V4.1-flash 的 476GB 权重里，有很大一块是体积庞大的 Engram 查表层。只要通过参数把这部分查表层挪到系统内存里去（这也是为什么机器跑起来后，1TB 内存里两个副本一共占掉了 785 GiB），剩下必须留在显存里的主干权重，4 张卡的 336GB 显存就稳稳装得下，还能留出空间放对话缓存。

想通了这笔显存账，我们顺着硬件的物理结构，把 8 张卡一分为二：

1. **Worker 0** 绑定 `GPU 0,1,2,3`（NUMA 0），开启 4 卡张量并行加专家并行（TP=4 + EP），监听本机 `8001` 端口；
2. **Worker 1** 绑定 `GPU 4,5,6,7`（NUMA 1），同样 4 卡并行，监听本机 `8002` 端口；
3. 前面放一个轻量级的 **`vllm-router`** 监听 `8000` 端口，统一对外提供标准 OpenAI 兼容接口，把请求分发给后面两个副本。

这样一来，每组 4 张卡只在自己那颗 CPU 内部协作，完全不用跨过 CPU 来回传数据，一台机器自然就变成了两条并排的快车道。

<!-- baoyu-skill prompt: 2.35:1宽银幕精密金属工业摄影与硬核GPU硬件结构示意图，深石墨拉丝金属底板，阳极氧化铝精密模块与冷峻棚拍光影，拉丝钛钢与CNC精加工铝合金质感。画面中央清晰呈现对称的工业金属硬件拓扑布局：顶部中央是一枚精雕钛银调度模块，泛着柔和翡翠绿指示灯，下方刻字：前端统一调度；左右两侧对称排布两组各四张紧凑的深枪灰服务器级GPU显卡阵列，中间由一条清晰的金属隔离槽分隔，左侧下方蚀刻金属铭牌标注：第一组四卡并行，右侧下方蚀刻金属铭牌标注：第二组四卡并行；底部横置一条银灰拉丝金属大容量内存条模块底座，微光导流线与两组显卡相连，铭牌标注：大内存分担查表与缓存。顶部居中排印清晰端正的银白无衬线简体中文大标题：顺着主板结构一分为二。禁止任何品牌Logo、英文杂字、水印、引号冒号与阿拉伯数字，所有汉字水平端正、笔画清晰锐利无变形。 --ar 21:9 -->

![顺着主板结构一分为二](/assets/images/illust-20261204-dual-tp4-numa-architecture.webp)

---

### 二、完整部署步骤：环境、命令与镜像说明

整个服务全部跑在 Docker 容器里，底层推理引擎是 **vLLM `0.34.0`**（内置 CUDA `13.0.2`，适配 Blackwell `sm120`，也就是 RTX 6000D 对应的芯片计算架构）。

动手前请确认三件事已经就位：
1. 宿主机装好了 NVIDIA 驱动和 NVIDIA Container Toolkit；
2. 模型权重已经下载到本地 NVMe 盘（下面的命令以 `/model/DeepSeek-V4.1-Flash-1017` 为例）；
3. 在宿主机建好两个独立的缓存目录，比如 `/opt/cache/dsv41f/w0` 和 `/opt/cache/dsv41f/w1`。两个副本的编译缓存一定要分开挂，不然同时启动时容易读写冲突报错。

> **关于镜像的坦诚说明**：下面命令里贴的是我们这台实测机器的原始运行配置，使用的镜像 `dsv41f/vllm-openai:v0.34.0-sm120-router-k5-prefill-burst-v1` 是基于官方 `vllm/vllm-openai:v0.34.0` 针对 Blackwell 芯片和 `k5 prefill burst` 打过补丁的内部构建版，环境变量 `DSV41_K5_PREFILL_BURST=5` 也是该补丁的专属开关。你在自己的机器上部署时，**直接把镜像名换成官方公版 `vllm/vllm-openai:v0.34.0`（或最新支持 DeepSeek V4.1 与 Blackwell 的官方镜像），同时删掉 `DSV41_K5_PREFILL_BURST=5` 这一行环境变量**，其余所有参数完全通用，可以直接跑通。

#### 第一步：启动 Worker 0（绑定 GPU 0–3，端口 8001）

```bash
docker run -d \
  --name dsv41f-w0 \
  --network host \
  --ipc host \
  --gpus '"device=0,1,2,3"' \
  -v /model/DeepSeek-V4.1-Flash-1017:/model/DeepSeek-V4.1-Flash-1017:ro \
  -v /opt/cache/dsv41f/w0:/root/.cache \
  -e NCCL_NET_DISABLE_INTRA=1 \
  -e NCCL_P2P_LEVEL=SYS \
  -e DSV41_K5_PREFILL_BURST=5 \
  -e VLLM_USE_RUST_FRONTEND=0 \
  -e VLLM_NO_USAGE_STATS=1 \
  -e DO_NOT_TRACK=1 \
  dsv41f/vllm-openai:v0.34.0-sm120-router-k5-prefill-burst-v1 \
  serve /model/DeepSeek-V4.1-Flash-1017 \
  --served-model-name deepseek-v4.1-flash-1017 \
  --host 127.0.0.1 --port 8001 \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --gpu-memory-utilization 0.98 \
  --max-model-len 131072 \
  --max-cudagraph-capture-size 192 \
  --max-num-seqs 64 \
  --block-size 64 \
  --kv-cache-dtype fp8 \
  --enable-prefix-caching \
  --enable-prompt-tokens-details \
  --kernel-config '{"enable_flashinfer_autotune":true}' \
  --reasoning-parser deepseek_v41 \
  --tool-call-parser deepseek_v41 \
  --enable-auto-tool-choice \
  --renderer-num-workers 4 \
  --moe-backend flashinfer_cutlass_afp8 \
  --max-num-batched-tokens 3072 \
  --linear-backend auto \
  --engram-config '{"cpu_offload":true}' \
  --kv-transfer-config '{"kv_connector":"OffloadingConnector","kv_role":"kv_both","kv_connector_extra_config":{"cpu_bytes_to_use":137438953472,"store_threshold":2}}' \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5}'
```

#### 第二步：启动 Worker 1（绑定 GPU 4–7，端口 8002）

Worker 1 的启动参数和 Worker 0 完全一样，只需要改四个地方：容器名改成 `dsv41f-w1`，显卡改成 `"device=4,5,6,7"`，缓存目录改成 `/opt/cache/dsv41f/w1`，端口改成 `8002`：

```bash
docker run -d \
  --name dsv41f-w1 \
  --network host \
  --ipc host \
  --gpus '"device=4,5,6,7"' \
  -v /model/DeepSeek-V4.1-Flash-1017:/model/DeepSeek-V4.1-Flash-1017:ro \
  -v /opt/cache/dsv41f/w1:/root/.cache \
  -e NCCL_NET_DISABLE_INTRA=1 \
  -e NCCL_P2P_LEVEL=SYS \
  -e DSV41_K5_PREFILL_BURST=5 \
  -e VLLM_USE_RUST_FRONTEND=0 \
  -e VLLM_NO_USAGE_STATS=1 \
  -e DO_NOT_TRACK=1 \
  dsv41f/vllm-openai:v0.34.0-sm120-router-k5-prefill-burst-v1 \
  serve /model/DeepSeek-V4.1-Flash-1017 \
  --served-model-name deepseek-v4.1-flash-1017 \
  --host 127.0.0.1 --port 8002 \
  --tensor-parallel-size 4 \
  --enable-expert-parallel \
  --gpu-memory-utilization 0.98 \
  --max-model-len 131072 \
  --max-cudagraph-capture-size 192 \
  --max-num-seqs 64 \
  --block-size 64 \
  --kv-cache-dtype fp8 \
  --enable-prefix-caching \
  --enable-prompt-tokens-details \
  --kernel-config '{"enable_flashinfer_autotune":true}' \
  --reasoning-parser deepseek_v41 \
  --tool-call-parser deepseek_v41 \
  --enable-auto-tool-choice \
  --renderer-num-workers 4 \
  --moe-backend flashinfer_cutlass_afp8 \
  --max-num-batched-tokens 3072 \
  --linear-backend auto \
  --engram-config '{"cpu_offload":true}' \
  --kv-transfer-config '{"kv_connector":"OffloadingConnector","kv_role":"kv_both","kv_connector_extra_config":{"cpu_bytes_to_use":137438953472,"store_threshold":2}}' \
  --speculative-config '{"method":"dspark","num_speculative_tokens":5}'
```

首次启动时，容器需要加载模型并自动调优算子，大概需要等待几分钟。可以用 `docker logs -f dsv41f-w0` 盯着进度，看到服务开始监听 `8001` 和 `8002` 就说明两个副本都准备好了。

#### 第三步：启动前端路由（统一对外端口 8000）

```bash
docker run -d \
  --name dsv41f-router \
  --network host \
  vllm/vllm-router:v0.1.17 \
  vllm-router \
  --host 0.0.0.0 --port 8000 \
  --worker-urls http://127.0.0.1:8001 http://127.0.0.1:8002 \
  --policy round_robin \
  --worker-startup-timeout-secs 1800 \
  --disable-retries
```

> 说明：上面是基准测速时的原始配置（用 `round_robin` 轮询且关闭重试，方便观察最真实的单次响应和报错）。如果你准备直接给团队日常使用，建议看本文第五节，把路由策略改成 `cache_aware` 并打开重试。

#### 第四步：发一条请求验收

服务起来之后，它原生支持 `/v1/chat/completions`、`/v1/responses` 和 `/v1/messages` 三种主流协议，常见的聊天客户端以及 Codex、Claude Code 都能直接接。先用一条 `curl` 试通：

```bash
curl http://127.0.0.1:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash-1017",
    "messages": [{"role": "user", "content": "用三句话介绍你自己。"}],
    "max_tokens": 512
  }'
```

只要接口正常返回回答，整套部署就算正式跑通了。

---

### 三、600 tokens/s 是怎么跑出来的？五个关键优化拆解

上面那段启动命令看着挺长，但真正决定速度和稳定性的，其实就是五个核心开关。咱们不用背缩写，逐个说清楚它们到底在干什么。

**1. 顺着 NUMA 拆成两个 4 卡副本（`--tensor-parallel-size 4 --enable-expert-parallel`）**

这是整套方案里收益最大的一步。没有 NVLink 的 8 卡机，强行 8 卡合算，跨 CPU 的通信时间全成了纯损耗。拆成两套 4 卡副本后，单副本并发上限是 `--max-num-seqs 64`，整机合计能同时挂 128 路请求，而且两个人同时提问时，请求直接落到不同的 4 张卡上，互不干扰。

**2. 打开 DSpark 5 步投机解码（`--speculative-config`）**

平时大模型吐字，是一个词算完再算下一个词，显卡大部分时间都在等数据搬运。打开 DSpark 投机解码并设成 `5` 之后，相当于模型自带了一个小助手，先一口气往前草拟 5 个词，主模型再一次性批量核对。只要猜对三四个，出字速度就能翻一倍多。这也是单人长回答能冲到 **234–294 tokens/s** 的直接原因。

**3. 把 1TB 大内存用起来（Engram 卸载 + 128GB KV 缓存卸载）**

很多人买服务器只盯着显卡显存，1TB 的系统内存买回来空转。这里我们开了两项卸载：

* `--engram-config '{"cpu_offload":true}'`：把体积很大的 Engram 查表层挪到系统内存里，这是 4 张卡装下整套模型的前提；
* `--kv-transfer-config`（`cpu_bytes_to_use: 137438953472`，即 128 GiB）：每套副本划出 128GB 内存当后备仓库，显存里放不下的对话历史先存进内存，下次接着聊直接调回来，不用从头再读一遍。

实查机器运行时，1TB 内存里有 **785 GiB** 都在踏踏实实干活，把珍贵的显卡显存全留给了最吃速度的计算和热缓存。

**4. 压紧显存、选对算子（FP8 缓存 + 混合精度 MoE 算子自动调优）**

* `--kv-cache-dtype fp8` 配合 `--block-size 64` 和 `--enable-prefix-caching`：用 FP8 格式压缩对话记忆，同样的显存能多塞进一倍的并发对话；打开前缀缓存后，多轮追问时前面聊过的内容直接复用，不用重算。
* `--moe-backend flashinfer_cutlass_afp8` 加上 `enable_flashinfer_autotune: true`：专门调用针对 Blackwell 芯片优化的混合精度 MoE 算子，并且让引擎在启动时自动挑出当前硬件跑得最快的那套计算内核。

**5. 锁死单机通信路径（`NCCL_NET_DISABLE_INTRA=1` 与 `NCCL_P2P_LEVEL=SYS`）**

服务器通常插了多张高速网卡（比如我们这台装了 4 张 ConnectX-8）。如果不加这两个环境变量，负责显卡间通信的底层库（NCCL）有时候会误走高速网卡绕远路。把它们显式锁在单机内部通道上，既稳又快。

---

### 四、完整测试过程与真实数据

部署完好不好用，不能凭感觉，也不能只拿“你好”这种短问题测。

我们分了两轮测试：第一轮摸单人和小并发的极限手感，第二轮模拟 300 人公司上班的高并发压力。

为了防止测出来的数据掺水，所有测试我们都加了三条硬规矩：
1. **直连机房服务器**，显式绕过本机代理和任何中转；
2. **长文档和并发压测全部注入随机前缀**，故意绕开前缀缓存，逼机器老老实实从头硬读；
3. **区分“首字时间（TTFT）”和“首正文时间”**——因为模型默认会先思考再给答案，只看首字容易低估用户实际等正文的时间。

#### 1. 单路与 4 路并发基准（12 月 2 日实测）

说明一下表里的口径：“单次输出上限 256 / 4096”指的是调用接口时传的 `max_tokens` 参数；“4 路并发”是 4 个请求在同一秒钟发出，每条最大输出 256 token。

| 测试场景 | 输入长度 | 首字时间 TTFT（中位） | 首正文时间（中位） | 生成速度（中位） | 说明 |
| :--- | ---: | ---: | ---: | ---: | :--- |
| 日常短问答（5 轮） | 36 tok | 0.22s | 0.53s | 163.1 tok/s | 5/5 完整出正文 |
| 常规长题（输出上限 256，6 轮） | 46 tok | 0.23s | — | **234.6 tok/s** | 256 上限内全在思考 |
| 常规长题（输出上限 4096，3 轮） | 46 tok | 0.14s | 9.67s | **294.0 tok/s** | 3/3 完整出正文 |
| 长文档硬读（~6K，2 轮） | 6,294 tok | 0.60s | 0.89s | 198.9 tok/s | 无缓存从头读 |
| 长文档硬读（~25K，2 轮） | 25,344 tok | 1.62s | 1.93s | 226.3 tok/s | 无缓存从头读 |
| 长文档硬读（~50K，2 轮） | 50,744 tok | **3.22s** | **3.42s** | 320.0 tok/s | 约七八万汉字，3 秒多开口 |
| **4 路并发**（单路输出上限 256） | 46 tok | **0.15s** | — | 单路 **188.8** / 整机 **648.8 tok/s** | 含等待时间，突破 600 tok/s |

这组数字里最让人踏实的不是 294 tok/s 的单路极速，而是扔进去 5 万多 token（换算成纯中文大概七八万字，差不多一本薄书）且完全不走缓存，它只花了 **3.22 秒**就开始开口，而且 24 轮直连测试 **0 超时、0 报错**。

#### 2. 模拟 300 人公司上班的高并发压测

单人快不算真本事，能扛住全公司同时用才行。我们把测试拆成两类真实工作负载：一类是日常办公问答（每条带约 2.4K 上下文），另一类是程序员重度用编码助手（每条带约 19.5K 无缓存长代码上下文），一路从 16 路加压到 32 路同时发起请求。

表里的 **P95** 表示 95% 的请求都能在这个时间内看到第一个字，用来衡量高峰期绝大多数人的最慢等待体验。

| 压测场景 | 成功率 | 平均输入 | TTFT 中位 / P95 | 单路速度（中位） | 整机综合输出 | 实际手感 |
| :--- | :---: | ---: | ---: | ---: | ---: | :--- |
| 办公问答 · 16 并发 | 16/16 | 2,437 tok | 1.10s / 1.53s | **96.8 tok/s** | 881.2 tok/s | 非常流畅 |
| 办公问答 · 24 并发 | 24/24 | 2,437 tok | 1.21s / 2.02s | **79.9 tok/s** | **1,267.0 tok/s** | 流畅，单机足够撑起 300 人办公 |
| 重度编码助手（Agent）· 16 并发 | 16/16 | 19,383 tok | 5.80s / 9.34s | **45.3 tok/s** | 346.0 tok/s | 可用，开启缓存路由后会更快 |
| 重度编码助手（Agent）· 24 并发 | 24/24 | 19,526 tok | 7.97s / 13.51s | 31.9 tok/s | 368.1 tok/s | 接近单机临界线 |
| 重度编码助手（Agent）· 32 并发 | 32/32 | 19,526 tok | 10.46s / 17.69s | 24.1 tok/s | 377.2 tok/s | 排队偏长，建议两台分摊 |

一共 **112 条高并发请求全部成功，0 报错、0 超时、没有一次显存溢出**。

边界也很清楚：如果是两三百人公司的日常问答、文档总结，**1 台 8 卡 RTX 6000D 绰绰有余**；如果是重度写代码的研发团队，同一秒涌进二三十个带着几万字代码库的请求，单台机器会开始排队，稳妥的做法是配 **2 台机器分摊，顺便互为备份**。

<!-- baoyu-skill prompt: 2.35:1宽银幕硬核精密金属工业风GPU实测信息图，深石墨拉丝金属底板，CNC倒角阳极氧化铝模块卡片，细微GPU散热鳍片机械纹理，极克制的冷青与翡翠绿LED微光指示灯。画面上半部分是极具工业美感的服务器GPU散热阵列微距侧拍，深枪灰金属鳍片与翡翠绿状态灯折射出冷冽高光；画面下半部分自左向右整齐排布四块倒角精雕的深灰金属铭牌卡片，每张卡片配有极简银色金属线框小图标，下方清晰水平标注银白无衬线简体中文：四路并发破六百、长文档三秒开口、百轮压测零报错、缓存路由更省时。顶部居中排印清晰端正的银白无衬线简体中文大标题：实测跑出的真实表现。禁止任何品牌Logo、英文杂字、水印、引号冒号与阿拉伯数字，所有汉字水平端正、笔画清晰锐利无变形。 --ar 21:9 -->

![实测跑出的真实表现](/assets/images/illust-20261204-benchmark-and-tuning.webp)

#### 3. 补充实测：如果需要 1M 超长上下文怎么办？

在 12 月 3 日的后续测试里，我们发现上面这种两套 4 卡副本的配置有一个现实局限：它的上下文上限设在 **128K**（`131072`），平时聊天完全够用，但如果用 Codex 连续修改超大文件，或者一次丢进几十万字的财报合同，容易撞到长度上限。

这里顺手提醒一句：**不是直接把本文命令里的 `--max-model-len` 改成 `1048576` 就能开出 1M 上下文**，而是需要调整并行形态。我们在同一档次的 8 卡 RTX 6000D 机器上，验证了另一套面向 **1M 超长上下文**的跑法——**`TP4 / DP2 / EP8`**（依然保留两路并行接请求，但把专家层跨 8 张卡摊开，腾出显存空间把上下文窗口拉满到 1M），并跑了一套完整的 8 维度体检：

* **超长文档精准检索（大海捞针测试）**：在 64K、128K、256K 的长文档里分别藏入一条关键信息，全部 **100% 精准找出**，其中 256K 无缓存从头硬读只花了 **18.31 秒**；
* **多轮前缀缓存**：约 13K 的长对话前缀，缓存命中率达到 **99.7%**，命中后等正文的时间从第一次冷启动的 1.25–1.80 秒直接压到 **0.40 秒**；
* **工具调用与结构化 JSON**：各测 10 轮，全部 **10/10 满分**，没有因为量化掉精度；
* **真实业务题与多模态看图**：6 类企业业务题 6/6 全对；看图识别总耗时 **0.52 秒**；
* **高并发与持续长稳**：40 路并发仅 **0.89 秒**全跑完（单路 **92.2 tok/s**）；8 路并发连续跑 3 分钟，每秒稳定处理 **5.73 次请求**（QPS 5.73），全程无一例模型报错或显存溢出。

这套 1M 形态唯一的代价，是因为专家层跨了 CPU，单人极限速度会从 `235 tok/s` 左右降到 **`105 tok/s`** 左右。但 105 tok/s 对肉眼阅读和写代码依然非常流畅。

所以选型其实很简单：
* **追求极致单路速度、日常 128K 够用** → 用本文的 **两套 4 卡副本（`2 × TP4`）**；
* **重度编码助手 + 超长文档全能主力** → 选 **8 卡联合的 1M 上下文方案（`TP4 / DP2 / EP8`）**。

---

### 五、从“跑通”到“正式上线”，提前避开这四个坑

压测跑通只是第一步，真正把服务开放给全公司用之前，我们在实测里踩出四个很现实的细节，建议上线前一次性改好：

**第一，把 `vllm-router` 的路由策略从 `round_robin` 改成 `cache_aware`。**
上面测速时用的是轮询（`round_robin`），它会把同一个用户的第 1 轮对话发给 Worker 0，第 2 轮发给 Worker 1。这样一来，辛辛苦苦打开的前缀缓存（Prefix Cache）每次都会落空。正式上线一定要改成 **`cache_aware`**（前缀缓存感知路由），让同一个会话尽量落在同一个副本上。这样多轮编码助手动辄 5 到 10 秒的等待时间，能直接压回 1 秒以内。

**第二，把显存占用率从 `0.98` 调回 `0.90–0.92`。**
`--gpu-memory-utilization 0.98` 是为了测速时把显存压到极致，但生产环境里随时可能进来高并发或者带大图的视觉请求，留 8% 到 10% 的安全垫，能大幅降低半夜触发显存溢出的风险。

**第三，提前管好“默认深度思考”开关。**
细心的朋友可能注意到了前面表格里的一个细节：长题放宽到 4096 上限时，模型 `0.14 秒` 就吐出了第一个字，但真正看到正文却等了 **`9.67 秒`**——中间那 9 秒多，它一直在闷头写思考过程。
好在我们在 12 月 3 日实测确认，DeepSeek V4.1-flash 对标准的关闭思考参数 **`enable_thinking=false`** 和 **`reasoning_effort="none"`** 都是原生生效的。关掉思考后，日常短题 **`0.21 秒`** 就能直接出正文。建议在前端或网关层按场景分流：查资料、写简单文案默认关思考，解复杂难题再打开。

**第四，去掉 `--disable-retries`，并在前面补一层网关。**
基准测试为了看清每一次真实失败才关闭重试，生产环境必须把 `--disable-retries` 去掉。另外，vLLM 默认不带完整的账号鉴权，上线前建议在 `8000` 端口前面挂一层统一的 API 网关，把 API Key 校验、单人限流和用量统计补齐。

---

### 六、附一个彩蛋实测：本地跑起来的“鹈鹕骑自行车”

测完吞吐和并发，最后顺手做了一道 AI 圈里很经典的“验货题”——让部署在本地的这台 DeepSeek V4.1-flash 直接用纯 SVG 代码画一只**骑自行车的鹈鹕**。

这道题看着像玩笑，其实很考验模型的空间感和代码精度：很多模型一量化、一部署，要么把车架画散架，要么把鹈鹕的脚画到轮子外面去。

下面就是我们这台 8 卡 RTX 6000D 上的 DeepSeek V4.1-flash 直接吐出来的 SVG 渲染效果：

![DeepSeek V4.1-flash 本地实测：纯 SVG 代码生成的鹈鹕骑自行车](/assets/images/test-20261204-dsv41f-pelican-bicycle.webp)

可以看到，前后轮辐、三角车架、链条、车座和车把的结构都对得上；鹈鹕稳稳坐在车座上，两只脚准确踩在踏板上，翅膀顺着扶上了车把，连标志性的大嘴兜、太阳和云朵都交代得清清楚楚。这也顺便印证了一件事：这套 FP8 + FP4 混合量化加上投机解码的本地部署，速度拉起来的同时，模型本身的智力和细节控制力并没有打折扣。

---

### 写在最后

把这套部署方式、参数和实测数据全公开出来，其实就想说一件很朴素的事：本地跑大模型，已经不再是只有大厂才能玩转的黑盒了。

看清硬件的连接方式，顺着主板结构把 8 张卡拆开，让 1TB 内存替显存分担压力，再把缓存和投机解码打开——每一步都有明确的来龙去脉。一台 8 卡 RTX 6000D，配上一套调顺的 vLLM，就能在自己的机房里安安静静地跑出 600 甚至上千 tokens/s 的真实吞吐。

如果你在自己的机器上照着跑通了，或者调出了更顺手的参数组合，欢迎随时交流。

---

### 相关阅读

- [从昇腾 950DT 到 8 卡 6000D 实测：本地跑大模型，终于算得过账了]({{ site.baseurl }}/local-inference-inflection-point)
- [测了我们共建的 128G 端侧算力盒子：把 125B 满血模型装进桌面，我给 Codex 搭了条专线]({{ site.baseurl }}/t5000-jetson-thor-edge-ai-box-test)
- [想买 M5 Ultra 512G 跑大模型？单台推理慢到怀疑人生]({{ site.baseurl }}/m5-ultra-512g-slow-inference-agent)
