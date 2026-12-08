---
layout: post
title: "Biến đổi đơn giản căn thức bậc hai"
chapter: '27'
order: 2
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Khai phương một tích và một thương, đưa thừa số ra ngoài hoặc vào trong dấu căn và trục căn thức ở mẫu."
---

Làm thế nào tính nhanh $\sqrt{18} + \sqrt{50} - \sqrt{8}$? Thoạt nhìn ba căn thức chẳng liên quan gì nhau, nhưng khi rút gọn chúng về cùng một "họ" $\sqrt{2}$, biểu thức bỗng thu gọn lại thành $3\sqrt{2} + 5\sqrt{2} - 2\sqrt{2} = 6\sqrt{2}$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng phép **khai phương một tích** ($\sqrt{AB} = \sqrt{A}\sqrt{B}$) và **một thương** ($\sqrt{\dfrac{A}{B}} = \dfrac{\sqrt{A}}{\sqrt{B}}$);
- **đưa thừa số ra ngoài dấu căn** ($\sqrt{A^2 B} = \lvert A \rvert \sqrt{B}$) và đưa vào trong dấu căn;
- **trục căn thức ở mẫu** bằng cách nhân lượng liên hợp $(A - B)(A + B) = A^2 - B^2$.

</div>

## Khai phương tích, thương và đưa thừa số ra ngoài dấu căn

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Khai phương tích và thương).** Với các biểu thức $A \ge 0, B \ge 0$:

$$\sqrt{A \cdot B} = \sqrt{A} \cdot \sqrt{B}, \qquad \sqrt{\dfrac{A}{B}} = \dfrac{\sqrt{A}}{\sqrt{B}} \quad (B > 0).$$
</div>

Khi rút gọn căn bậc hai, ta tách phần chính phương ra ngoài: $\sqrt{A^2 B} = \lvert A \rvert \sqrt{B}$ ($B \ge 0$).

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Rút gọn: $P = \sqrt{48} - 2\sqrt{27} + \sqrt{75}$.

$$P = \sqrt{16 \cdot 3} - 2\sqrt{9 \cdot 3} + \sqrt{25 \cdot 3} = 4\sqrt{3} - 6\sqrt{3} + 5\sqrt{3} = 3\sqrt{3}.$$
</div>

## Trục căn thức ở mẫu

Để khử dấu căn nằm dưới mẫu số:
- Dạng $\dfrac{A}{\sqrt{B}}$ ($B > 0$): nhân cả tử và mẫu với $\sqrt{B}$ để được $\dfrac{A\sqrt{B}}{B}$.
- Dạng $\dfrac{C}{\sqrt{A} \pm \sqrt{B}}$ ($A, B \ge 0, A \neq B$): nhân cả tử và mẫu với **biểu thức liên hợp** $\sqrt{A} \mp \sqrt{B}$ để mẫu trở thành $A - B$!

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Trục căn thức ở mẫu: $\dfrac{4}{\sqrt{5} - 1} = \dfrac{4(\sqrt{5} + 1)}{(\sqrt{5} - 1)(\sqrt{5} + 1)} = \dfrac{4(\sqrt{5} + 1)}{5 - 1} = \sqrt{5} + 1$.
</div>

## Minh hoạ: Từng bước đưa thừa số ra ngoài dấu căn

Hãy chọn các căn thức bên dưới hoặc bấm "Chạy lại hiệu ứng" để xem từng bước tách số chính phương ra ngoài dấu căn:

{% include interactive-frame.html path="interactives/chapter27/sqrt-simplify.html" title="Minh hoạ: Đưa thừa số ra ngoài dấu căn" description="Quan sát từng bước tách số chính phương và đưa thừa số ra ngoài dấu căn." height="240px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Tính: $\sqrt{16 \cdot 25}$ và $\sqrt{\dfrac{49}{81}}$.

<details>
<summary>Đáp án</summary>

$\sqrt{16 \cdot 25} = 4 \cdot 5 = 20$; $\quad \sqrt{\dfrac{49}{81}} = \dfrac{7}{9}$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $Q = 2\sqrt{18} + \sqrt{32} - \sqrt{50}$.

<details>
<summary>Đáp án</summary>

$Q = 2 \cdot 3\sqrt{2} + 4\sqrt{2} - 5\sqrt{2} = 6\sqrt{2} + 4\sqrt{2} - 5\sqrt{2} = 5\sqrt{2}$.

</details>

**Bài tập 3 (Vận dụng).** Trục căn thức ở mẫu và rút gọn: $M = \dfrac{6}{\sqrt{7} + 2} - \sqrt{28}$.

<details>
<summary>Đáp án</summary>

$\dfrac{6}{\sqrt{7} + 2} = \dfrac{6(\sqrt{7} - 2)}{7 - 4} = 2(\sqrt{7} - 2) = 2\sqrt{7} - 4$.
Mà $\sqrt{28} = 2\sqrt{7}$, nên $M = (2\sqrt{7} - 4) - 2\sqrt{7} = -4$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phép khai phương chỉ tách được cho **tích và thương**, **tuyệt đối không** tách cho tổng ($\sqrt{A + B} \neq \sqrt{A} + \sqrt{B}$)!
- Gặp mẫu dạng $\sqrt{A} \pm \sqrt{B}$, nhân tử và mẫu với **liên hợp** $\sqrt{A} \mp \sqrt{B}$.
</div>
