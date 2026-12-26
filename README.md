# Calculus Visual Lab · 微积分可视化实验室

一个零依赖、可交互的数学演示网页，展示为什么圆环截面是大圆减小圆，以及为什么两条无限延伸的函数曲线面积可能不同。

## 直接运行 / Quick start

打开 index.html 即可离线体验。也可通过本地静态服务运行：

    python -m http.server 8000

访问 http://127.0.0.1:8000/（无账户、API 或运行依赖）。可部署到任意静态网站服务。

- 圆环：内半径与旋转角度滑块；外半径固定为 3，完整环面积为 π(9−r²)。
- 反常积分：比较从 1 到 b 的两个积分，1/x² 积分为 1−1/b，1/x 积分为 ln b。
- 自动演示、暂停、手动拖动后暂停；屏幕缩放自动重画；支持系统减少动画设置。

The figures are generated directly with SVG and elementary formulas. No textbook pages, exam questions, external assets, or user data are included.

## 测试 / Tests

    python -m pip install -r requirements-dev.txt
    python -m playwright install chromium
    python tests/verify.py

使用实际浏览器验证面积、曲线、滑块、播放/暂停与窄屏布局。详见 docs/test-evidence.json。本项目为教学演示，不包含课程材料。

## License

No open-source license has been assigned here; the author can choose one later.
