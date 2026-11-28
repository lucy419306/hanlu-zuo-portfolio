# 超链接和媒体播放测试报告

检查日期：2026-11-28。P7 按单页 `Portfolio (15).pdf` 更新，其余页面保持原版；网站路径均为相对路径。

## 目录跳转

P3 的 9 个透明热区分别指向 P4、P7、P11、P14、P15、P17、P18、P21、P22。浏览器辅助功能树可识别 9 个链接及目标页，锚点页面均存在。热区为 SVG 坐标，随 16:9 页缩放。

## 外部链接

| 页 | 显示或可点击文字 | 目标 | 本环境请求 |
| --- | --- | --- | --- |
| 7 | Experience the Project | `https://lucy419306.github.io/art/` | HTTP 200 |
| 17 | Play the Game（How Did I Die?） | `https://lucy419306.github.io/how-did-i-die/` | HTTP 200 |
| 17 | Play the Game（Animal Breakout） | `https://lucy419306.github.io/animal-breakout/` | HTTP 200 |
| 21 | Listen to the Song（When the Rain Stops, Let’s Play Volleyball） | `https://163cn.tv/blJYc51X` | HTTP 200，重定向到网易云音乐 |
| 21 | Listen to the Song（i Do） | `https://163cn.tv/blJXRsLv` | HTTP 200，重定向到网易云音乐 |

所有外链均设为新标签页打开，使用 `noopener noreferrer`。P7 的透明热区随新版“Experience the Project”文字下移；P17、P21 保持原坐标。P21 PDF 内第一条链接附带 `?utm_source=chatgpt.com`，网页按用户给定的干净 URL 链接。

## 动态媒体

| 页 | 文件 | 原始时长或帧数 | 检查结果 |
| --- | --- | --- | --- |
| 11 | `dense_cap_deeper_occipital_remove_free_compress_v2_8.gif` | 91 帧，10.73 秒，loop=0（无限循环） | 懒加载成功，原文件 SHA-256 与提供素材一致；随新版 PDF 的 3D 模型区域同步移动，保留原裁剪 |
| 14 | `8b7d915e77105b7769e5f51030fbdfbc.mp4` | 59.11 秒，1280 × 720，H.264 + AAC | 点击后生成原生播放器并开始播放；保留控制栏、音轨和完整文件 |
| 17 | `trailer.mp4` | 54.08 秒，显示比例 16:9，H.264 + AAC | 键盘 Enter 激活后生成播放器并开始播放；Safari 原生控制栏显示暂停、进度、音量与 54 秒时长 |

视频默认不自动播放；海报区域在播放前显示 PDF 原画面。视频文件和 GIF 没有重编码，复制件与原始素材的 SHA-256 一致。视频播放器和 GIF 不参与文档布局，始终在原区域内。

## 无障碍与资源

22 页均有从 PDF 提取的视觉隐藏文字。目录、外链、视频按钮、P14 的 “Watch the Film” 文字以及 PDF 下载入口均有可访问名称。页面图片懒加载（首屏除外），视频仅在激活时请求。

## GitHub Pages 线上资源

公开网址：`https://lucy419306.github.io/hanlu-zuo-portfolio/`。2026-11-28 检查主页及 30 个资源，全部返回 HTTP 200，其中包含 22 张 PNG、两段 MP4、GIF、PDF、两张视频海报、CSS 和 JavaScript。对 `trailer.mp4` 的 GET Range 请求返回 HTTP 206，支持浏览器分段加载和拖动进度。

## 未完成的环境检查

Chrome 和 macOS Safari 的本地浏览器预览已检查。美国网络出口、网易云音乐在美国地区的可播放性及真实手机双指缩放尚未验证。
