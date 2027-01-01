# 2027-01-01 · 扩展至8个非 Apollo 事件样本

新增 ISS025-E-11794（NASA Gateway manual Features LIGHTNING/SPRITES）、ISS040-E-81424（caption 记录两处 lightning flashes）、ISS066-E-25062（caption 记录 lightning among clouds）。累计 8 个事件帧、32 张邻帧、40 张图像：
- Caption tier 5 个：ISS036-E-22863、ISS040-E-81424、ISS044-E-45215、ISS066-E-25062、ISS071-E-234765。
- Manual-feature tier 3 个：ISS006-E-32170、ISS025-E-11794、ISS030-E-265035。

## 单帧组件特征（每个事件所在五帧组内排名）
- Caption tier：高亮连通域面积阈值20、组件>1000px，Top-1 4/5、Top-3 5/5；阈值40 Top-1/Top-3 5/5。
- Manual-feature tier：阈值20 Top-1 1/3、Top-3 2/3；阈值40 Top-1 1/3、Top-3 1/3。
- 阈值和特征为标签后探索，非预注册；阈值40的完美命中可能过拟合。

## 时序差分（小图统一缩至320×214）
- Caption tier：Top-1 2/5、Top-3 3/5。
- Manual-feature tier：Top-1 0/3、Top-3 3/3。
- 简单时序正残差没有稳定提高caption事件排序。

## 证据边界
邻帧不保证严格负例；只有8个事件，不能估计未知事件总体Recall。必须扩大到至少30个独立事件，并按任务/相机留出测试。

Drive新增5个文件，独立MD5核验PASS：[RUN-20270101-211410](https://drive.google.com/drive/folders/1W1EmaED2m8dsAEZfC8BeThXWd65X9zHi)。
