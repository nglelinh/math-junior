---
layout: post
title: "Phương trình lượng giác cơ bản"
chapter: '43'
order: 5
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Công thức nghiệm của bốn phương trình lượng giác cơ bản sin x = m, cos x = m, tan x = m, cot x = m và cách chọn nghiệm trong khoảng."
---

Khác với phương trình bậc nhất hay bậc hai chỉ có $1$ hoặc $2$ nghiệm, một phương trình lượng giác như $\sin x = \dfrac{1}{2}$ có tới **vô số nghiệm** lặp đi lặp lại mỗi chu kì $2\pi$ — tương ứng với những thời điểm con lắc đi qua cùng một vị trí hoặc thuỷ triều đạt cùng một độ cao!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết chính xác công thức nghiệm của $4$ phương trình lượng giác cơ bản ($\sin x = m$, $\cos x = m$, $\tan x = m$, $\cot x = m$);
- nhận biết các trường hợp đặc biệt ($m = 0, 1, -1$);
- tìm nghiệm thuộc một khoảng hoặc đoạn cho trước (như $[0; 2\pi]$).

</div>

## Công thức nghiệm bốn phương trình cơ bản

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Nghiệm phương trình lượng giác cơ bản, với $k \in \mathbb{Z}$).**
1. **$\sin x = \sin \alpha$:** $\iff \left[\begin{array}{l} x = \alpha + k2\pi \\ x = \pi - \alpha + k2\pi. \end{array}\right.$ *(Vô nghiệm nếu $\lvert m \rvert > 1$.)*
2. **$\cos x = \cos \alpha$:** $\iff \left[\begin{array}{l} x = \alpha + k2\pi \\ x = -\alpha + k2\pi. \end{array}\right.$ *(Vô nghiệm nếu $\lvert m \rvert > 1$.)*
3. **$\tan x = \tan \alpha$:** $\iff x = \alpha + k\pi$.
4. **$\cot x = \cot \alpha$:** $\iff x = \alpha + k\pi$.
</div>

**Các trường hợp đặc biệt rất gọn:**
- $\sin x = 0 \iff x = k\pi$; $\;\sin x = 1 \iff x = \dfrac{\pi}{2} + k2\pi$; $\;\sin x = -1 \iff x = -\dfrac{\pi}{2} + k2\pi$.
- $\cos x = 0 \iff x = \dfrac{\pi}{2} + k\pi$; $\;\cos x = 1 \iff x = k2\pi$; $\;\cos x = -1 \iff x = \pi + k2\pi$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải phương trình: $\cos\left(2x - \dfrac{\pi}{3}\right) = \dfrac{\sqrt{3}}{2}$.

Vì $\dfrac{\sqrt{3}}{2} = \cos\dfrac{\pi}{6}$, nên:
$$\left[\begin{array}{l} 2x - \dfrac{\pi}{3} = \dfrac{\pi}{6} + k2\pi \\ 2x - \dfrac{\pi}{3} = -\dfrac{\pi}{6} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} 2x = \dfrac{\pi}{2} + k2\pi \\ 2x = \dfrac{\pi}{6} + k2\pi \end{array}\right. \iff \left[\begin{array}{l} x = \dfrac{\pi}{4} + k\pi \\ x = \dfrac{\pi}{12} + k\pi \end{array}\right. \quad (k \in \mathbb{Z}).$$
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Giải phương trình: $\sin x = \dfrac{\sqrt{2}}{2}$.

<details>
<summary>Đáp án</summary>

$\sin x = \sin\dfrac{\pi}{4} \iff x = \dfrac{\pi}{4} + k2\pi$ hoặc $x = \dfrac{3\pi}{4} + k2\pi$ ($k \in \mathbb{Z}$).

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $\tan\left(x + \dfrac{\pi}{6}\right) = \sqrt{3}$.

<details>
<summary>Đáp án</summary>

$\tan\left(x + \dfrac{\pi}{6}\right) = \tan\dfrac{\pi}{3} \iff x + \dfrac{\pi}{6} = \dfrac{\pi}{3} + k\pi \iff x = \dfrac{\pi}{6} + k\pi$ ($k \in \mathbb{Z}$).

</details>

**Bài tập 3 (Vận dụng).** Tìm tất cả các nghiệm của phương trình $\cos 2x = 0$ thuộc khoảng $(0; \pi)$.

<details>
<summary>Đáp án</summary>

$\cos 2x = 0 \iff 2x = \dfrac{\pi}{2} + k\pi \iff x = \dfrac{\pi}{4} + k\dfrac{\pi}{2}$ ($k \in \mathbb{Z}$).
Thử các giá trị $k$ để $0 < x < \pi$:
- $k = 0 \implies x = \dfrac{\pi}{4}$ (nhận);
- $k = 1 \implies x = \dfrac{3\pi}{4}$ (nhận).
Vậy có $2$ nghiệm là $\dfrac{\pi}{4}$ và $\dfrac{3\pi}{4}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\sin$ và $\cos$ có $2$ họ nghiệm với đuôi **$+ k2\pi$** (trừ giá trị $0, \pm 1$).
- $\tan$ và $\cot$ chỉ có $1$ họ nghiệm với đuôi **$+ k\pi$**.
- Không được viết lẫn lộn độ ($^\circ$) và radian ($\pi$) trong cùng một công thức nghiệm!
</div>
