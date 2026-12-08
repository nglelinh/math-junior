---
layout: post
title: "Giá trị lượng giác của một góc từ 0° đến 180°"
chapter: '36'
order: 1
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Mở rộng định nghĩa sin, cos, tan, cot cho góc tù trên nửa đường tròn đơn vị và tính chất hai góc bù nhau."
---

Ở lớp 9 ta chỉ mới tính $\sin, \cos$ cho góc nhọn trong tam giác vuông ($0^\circ < \alpha < 90^\circ$). Nhưng một tam giác thường hoàn toàn có thể có góc tù như $120^\circ$ hoặc $150^\circ$! Đặt góc đó lên **nửa đường tròn đơn vị**, ta mở rộng được ngay giá trị lượng giác cho mọi góc từ $0^\circ$ đến $180^\circ$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ theo toạ độ điểm $M(x_0; y_0)$ trên nửa đường tròn đơn vị;
- xác định dấu của giá trị lượng giác góc tù ($\sin > 0$, còn $\cos, \tan, \cot < 0$);
- áp dụng tính chất **hai góc bù nhau** ($\alpha$ và $180^\circ - \alpha$).

</div>

## Định nghĩa trên nửa đường tròn đơn vị

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** Trên mặt phẳng toạ độ $Oxy$, xét **nửa đường tròn đơn vị** (tâm $O$, bán kính $R = 1$, nằm phía trên trục $Ox$). Với mỗi góc $\alpha$ ($0^\circ \le \alpha \le 180^\circ$), xác định điểm $M(x_0; y_0)$ trên nửa đường tròn sao cho $\widehat{xOM} = \alpha$. Khi đó:

$$\sin\alpha = y_0, \qquad \cos\alpha = x_0, \qquad \tan\alpha = \dfrac{y_0}{x_0}\; (\alpha \neq 90^\circ), \qquad \cot\alpha = \dfrac{x_0}{y_0}\; (\alpha \neq 0^\circ, 180^\circ).$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Hai góc bù nhau).** Với mọi góc $\alpha$ ($0^\circ \le \alpha \le 180^\circ$):

$$\sin(180^\circ - \alpha) = \sin\alpha, \qquad \cos(180^\circ - \alpha) = -\cos\alpha,$$

$$\tan(180^\circ - \alpha) = -\tan\alpha, \qquad \cot(180^\circ - \alpha) = -\cot\alpha.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Tính $\sin 150^\circ$, $\cos 120^\circ$, $\tan 135^\circ$.

- $\sin 150^\circ = \sin(180^\circ - 30^\circ) = \sin 30^\circ = \dfrac{1}{2}$.
- $\cos 120^\circ = -\cos 60^\circ = -\dfrac{1}{2}$.
- $\tan 135^\circ = -\tan 45^\circ = -1$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Tính $\sin 120^\circ$, $\cos 150^\circ$, $\cos 90^\circ$.

<details>
<summary>Đáp án</summary>

$\sin 120^\circ = \dfrac{\sqrt{3}}{2}$; $\;\cos 150^\circ = -\dfrac{\sqrt{3}}{2}$; $\;\cos 90^\circ = 0$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\cos\alpha = -\dfrac{3}{5}$ ($0^\circ < \alpha < 180^\circ$). Tính $\sin\alpha$ và $\tan\alpha$.

<details>
<summary>Đáp án</summary>

Vì $0^\circ < \alpha < 180^\circ$ nên $\sin\alpha > 0$.
Từ $\sin^2\alpha + \cos^2\alpha = 1 \implies \sin\alpha = \sqrt{1 - \dfrac{9}{25}} = \dfrac{4}{5}$.
$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = -\dfrac{4}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Tính giá trị biểu thức $A = \cos 20^\circ + \cos 40^\circ + \cos 140^\circ + \cos 160^\circ$.

<details>
<summary>Đáp án</summary>

Vì $\cos 160^\circ = -\cos 20^\circ$ và $\cos 140^\circ = -\cos 40^\circ$ nên $A = (\cos 20^\circ - \cos 20^\circ) + (\cos 40^\circ - \cos 40^\circ) = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Với $\alpha \in (90^\circ; 180^\circ)$ (góc tù): $\sin\alpha$ **dương**, còn $\cos\alpha, \tan\alpha, \cot\alpha$ đều **âm**.
- Hai góc bù nhau: $\sin$ giữ nguyên dấu, ba hàm còn lại đổi dấu!
</div>
