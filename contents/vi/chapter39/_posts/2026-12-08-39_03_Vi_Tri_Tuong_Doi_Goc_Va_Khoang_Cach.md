---
layout: post
title: "Vị trí tương đối, góc và khoảng cách"
chapter: '39'
order: 3
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Xét vị trí tương đối của hai đường thẳng, công thức tính góc giữa hai đường thẳng và khoảng cách từ một điểm đến một đường thẳng."
---

Khi đã có phương trình tổng quát $ax + by + c = 0$, ta không chỉ biết hai đường thẳng cắt nhau, song song hay trùng nhau mà còn tính được chính xác **góc nhọn** giữa chúng và **khoảng cách ngắn nhất** từ một điểm tới một đường thẳng chỉ bằng một phép thay số gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xét **vị trí tương đối** (cắt nhau, song song, trùng nhau, vuông góc) của hai đường thẳng và tìm toạ độ giao điểm;
- tính **góc giữa hai đường thẳng** bằng công thức $\cos\varphi = \lvert\cos(\vec{n}_1, \vec{n}_2)\rvert$;
- chứng minh sơ bộ và áp dụng thành thạo công thức **khoảng cách từ điểm $M(x_0; y_0)$ đến đường thẳng $\Delta$**, cũng như khoảng cách giữa hai đường thẳng song song.

</div>

## Bài toán mở đầu

Một ngôi nhà nằm ở vị trí $M(1; 4)$ trên bản đồ quy hoạch $Oxy$, gần một tuyến đường cao tốc chạy thẳng theo phương trình $\Delta: 3x - 4y + 4 = 0$ (đơn vị trăm mét). Để thiết kế đường ống thoát nước hoặc lắp hàng rào chống ồn ngắn nhất nối từ ngôi nhà ra thẳng mép đường $\Delta$, kĩ sư cần biết chính xác khoảng cách vuông góc từ $M$ đến $\Delta$ dài bao nhiêu mét.

Liệu ta có cần tìm toạ độ chân đường vuông góc $H$ rồi mới tính độ dài $MH$, hay có một công thức tính thẳng khoảng cách này chỉ trong một dòng?

**Câu hỏi:** Vị trí tương đối, góc giữa hai đường thẳng và khoảng cách từ một điểm đến một đường thẳng được tính trực tiếp từ các hệ số $a, b, c$ như thế nào?

## Trực giác và Khám phá

Để hiểu công thức khoảng cách $d(M, \Delta)$ từ điểm $M(x_0; y_0)$ đến $\Delta: ax + by + c = 0$, hãy lấy một điểm $A(x_A; y_A)$ bất kì nằm trên $\Delta$ (nên $ax_A + by_A + c = 0 \implies c = -ax_A - by_A$).

Gọi $H$ là hình chiếu vuông góc của $M$ trên $\Delta$. Vì $\overrightarrow{HM}$ cùng phương với VTPT $\vec{n} = (a; b)$, hình chiếu của vector $\overrightarrow{AM}$ lên phương $\vec{n}$ có độ dài đúng bằng $HM$. Theo tích vô hướng:

$$\lvert \vec{n} \cdot \overrightarrow{AM} \rvert = \lvert \vec{n} \rvert \cdot HM \implies HM = \frac{\lvert a(x_0 - x_A) + b(y_0 - y_A) \rvert}{\sqrt{a^2 + b^2}} = \frac{\lvert a x_0 + b y_0 + c \rvert}{\sqrt{a^2 + b^2}}!$$

Tất cả ẩn số $x_A, y_A$ tự động triệt tiêu vào đúng hằng số $c$! Ta chỉ cần thay thẳng toạ độ $(x_0; y_0)$ vào vế trái của phương trình $\Delta$, lấy trị tuyệt đối rồi chia cho độ dài VTPT $\sqrt{a^2 + b^2}$.

Hãy bấm lên lưới toạ độ trong minh hoạ dưới đây để đặt điểm $M(x_0; y_0)$ và xem đoạn vuông góc màu đỏ từ $M$ hạ xuống đường thẳng $\Delta: 3x - 4y + 4 = 0$ thay đổi như thế nào:

{% include interactive-frame.html path="interactives/chapter39/line-distance.html" title="Minh hoạ: Khoảng cách từ điểm đến đường thẳng" description="Đặt điểm M(x₀; y₀) trên mặt phẳng Oxy để tính trực tiếp khoảng cách d(M, Δ)." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Vị trí tương đối của hai đường thẳng).** Cho hai đường thẳng $\Delta_1: a_1 x + b_1 y + c_1 = 0$ và $\Delta_2: a_2 x + b_2 y + c_2 = 0$. Xét hệ phương trình:

$$\begin{cases} a_1 x + b_1 y + c_1 = 0 \\ a_2 x + b_2 y + c_2 = 0. \end{cases}$$

- Hệ có **nghiệm duy nhất** $\iff a_1 b_2 - a_2 b_1 \ne 0$: $\Delta_1$ **cắt** $\Delta_2$ tại điểm có toạ độ là nghiệm của hệ.
- Hệ **vô nghiệm** ($\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} \ne \dfrac{c_1}{c_2}$ khi $a_2, b_2, c_2 \ne 0$): $\Delta_1$ **song song** với $\Delta_2$.
- Hệ **vô số nghiệm** ($\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} = \dfrac{c_1}{c_2}$): $\Delta_1$ **trùng** với $\Delta_2$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Góc giữa hai đường thẳng).** Góc $\varphi \in [0^\circ; 90^\circ]$ giữa hai đường thẳng $\Delta_1: a_1 x + b_1 y + c_1 = 0$ và $\Delta_2: a_2 x + b_2 y + c_2 = 0$ được tính bởi:

$$\cos\varphi = \frac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lvert \vec{n}_1 \rvert \cdot \lvert \vec{n}_2 \rvert} = \frac{\lvert a_1 a_2 + b_1 b_2 \rvert}{\sqrt{a_1^2 + b_1^2}\sqrt{a_2^2 + b_2^2}}.$$

Đặc biệt: $\Delta_1 \perp \Delta_2 \iff a_1 a_2 + b_1 b_2 = 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Khoảng cách từ điểm đến đường thẳng).** Khoảng cách từ điểm $M(x_0; y_0)$ đến đường thẳng $\Delta: ax + by + c = 0$ là:

$$d(M, \Delta) = \frac{\lvert a x_0 + b y_0 + c \rvert}{\sqrt{a^2 + b^2}}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai lỗi sai rất hay mất điểm!**

1. **Quên dấu giá trị tuyệt đối:** Góc giữa hai đường thẳng luôn nằm từ $0^\circ$ đến $90^\circ$ (nên $\cos\varphi \ge 0$), và khoảng cách luôn không âm ($d \ge 0$). Nếu quên dấu $\lvert \dots \rvert$ ở tử số, bạn có thể ra góc tù hoặc khoảng cách âm!
2. **Thay thẳng toạ độ vào phương trình khi chưa chuyển hết về một vế:** Trước khi dùng công thức khoảng cách $d(M, \Delta)$, phải đưa phương trình đường thẳng về đúng dạng $ax + by + c = 0$ (vế phải bằng $0$). Ví dụ đường thẳng $y = 2x + 3$ phải viết thành $2x - y + 3 = 0$ rồi mới áp dụng công thức.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính khoảng cách từ điểm đến đường thẳng).** Tính khoảng cách từ điểm $M(1; 4)$ đến đường thẳng $\Delta: 3x - 4y + 4 = 0$.

**Lời giải.**
Áp dụng công thức khoảng cách từ $M(1; 4)$ đến $\Delta$:

$$d(M, \Delta) = \frac{\lvert 3 \cdot 1 - 4 \cdot 4 + 4 \rvert}{\sqrt{3^2 + (-4)^2}} = \frac{\lvert 3 - 16 + 4 \rvert}{\sqrt{9 + 16}} = \frac{\lvert -9 \rvert}{5} = \frac{9}{5} = 1{,}8.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Xét vị trí tương đối và tìm giao điểm).** Cho đường thẳng $d_1: 2x - y + 3 = 0$. Hãy xét vị trí tương đối của $d_1$ với từng đường thẳng sau và tìm giao điểm (nếu có):
1. $d_2: 4x - 2y + 6 = 0$;
2. $d_3: 2x - y - 5 = 0$;
3. $d_4: x + 2y - 1 = 0$.

**Lời giải.**
1. Với $d_2$: ta có $\dfrac{2}{4} = \dfrac{-1}{-2} = \dfrac{3}{6} = \dfrac{1}{2}$, nên $d_1$ và $d_2$ **trùng nhau**.
2. Với $d_3$: ta có $\dfrac{2}{2} = \dfrac{-1}{-1} \ne \dfrac{3}{-5}$, nên $d_1$ và $d_3$ **song song**.
3. Với $d_4$: $\vec{n}_1 = (2; -1)$, $\vec{n}_4 = (1; 2)$. Vì $\vec{n}_1 \cdot \vec{n}_4 = 2\cdot 1 + (-1)\cdot 2 = 0$ nên $d_1$ và $d_4$ **cắt nhau và vuông góc với nhau**.
   Giải hệ $\begin{cases} 2x - y + 3 = 0 \\ x + 2y - 1 = 0 \end{cases} \iff \begin{cases} y = 2x + 3 \\ x + 2(2x + 3) - 1 = 0 \end{cases} \iff \begin{cases} x = -1 \\ y = 1. \end{cases}$
   Giao điểm là $I(-1; 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính góc giữa hai đường thẳng).** Tính góc giữa đường thẳng $\Delta_1: x - y + 2 = 0$ và $\Delta_2: y - 5 = 0$.

**Lời giải.**
- VTPT của $\Delta_1$ là $\vec{n}_1 = (1; -1)$; VTPT của $\Delta_2$ là $\vec{n}_2 = (0; 1)$.
- Áp dụng công thức góc giữa hai đường thẳng:
  $$\cos\varphi = \frac{\lvert 1 \cdot 0 + (-1) \cdot 1 \rvert}{\sqrt{1^2 + (-1)^2}\sqrt{0^2 + 1^2}} = \frac{\lvert -1 \rvert}{\sqrt{2} \cdot 1} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}.$$
- Suy ra $\varphi = 45^\circ$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính diện tích tam giác bằng công thức khoảng cách).** Cho ba điểm $A(1; 1)$, $B(5; 4)$, $C(2; -2)$. Tính diện tích $\triangle ABC$.

**Lời giải.**
- Độ dài cạnh đáy $AB$:
  $$AB = \sqrt{(5 - 1)^2 + (4 - 1)^2} = \sqrt{4^2 + 3^2} = 5.$$
- Viết phương trình đường thẳng $AB$: có VTCP $\overrightarrow{AB} = (4; 3) \implies$ VTPT $\vec{n} = (3; -4)$.
  Phương trình $AB$ qua $A(1; 1)$: $3(x - 1) - 4(y - 1) = 0 \iff 3x - 4y + 1 = 0$.
- Chiều cao hạ từ $C(2; -2)$ xuống $AB$ chính là khoảng cách từ $C$ đến đường thẳng $AB$:
  $$h = d(C, AB) = \frac{\lvert 3 \cdot 2 - 4 \cdot (-2) + 1 \rvert}{\sqrt{3^2 + (-4)^2}} = \frac{\lvert 6 + 8 + 1 \rvert}{5} = \frac{15}{5} = 3.$$
- Diện tích $\triangle ABC$:
  $$S_{\triangle ABC} = \frac{1}{2} \cdot AB \cdot h = \frac{1}{2} \cdot 5 \cdot 3 = 7{,}5.$$
</div>

## Ứng dụng

- **Tính khoảng cách ngắn nhất trong quy hoạch và giao thông:** Từ vị trí khu dân cư hay trụ sở cấp cứu $M(x_0; y_0)$ đến tuyến đường thẳng $\Delta$, công thức $d(M, \Delta)$ cho biết ngay chiều dài đoạn đường nhánh ngắn nhất cần mở.
- **Kiểm tra va chạm trong game và đồ họa (Collision Detection):** Để biết một quả bóng tâm $I(x_0; y_0)$ bán kính $R$ có chạm vào bức tường thẳng $\Delta$ hay chưa, phần mềm chỉ cần tính $d(I, \Delta)$ và so sánh với $R$: nếu $d(I, \Delta) \le R$ thì xảy ra va chạm!
- **Tính góc cắt trong thiết kế cơ khí CNC:** Khi máy cắt laser chuyển hướng từ rãnh thẳng $\Delta_1$ sang rãnh thẳng $\Delta_2$, góc rẽ được tính nhanh từ VTPT hai đường thẳng để điều chỉnh tốc độ đầu cắt phù hợp.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Tính khoảng cách từ điểm $A(-2; 3)$ đến đường thẳng $d: 6x - 8y + 16 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$$d(A, d) = \frac{\lvert 6(-2) - 8(3) + 16 \rvert}{\sqrt{6^2 + (-8)^2}} = \frac{\lvert -12 - 24 + 16 \rvert}{10} = \frac{20}{10} = 2.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa khoảng cách từ điểm và khoảng cách hai đường song song]({{ site.baseurl }}/public/images/chapter39/ex_39_03_parallel_dist.svg)

Cho hai đường thẳng song song $d_1: 4x - 3y + 1 = 0$ và $d_2: 4x - 3y - 9 = 0$. Nếu một điểm $M$ chạy dọc trên $d_1$ thì khoảng cách từ $M$ đến $d_2$ có thay đổi theo vị trí của $M$ không? Tính khoảng cách giữa $d_1$ và $d_2$.

<details markdown="1">
<summary>Đáp án</summary>

**Không thay đổi**, vì hai đường thẳng song song cách đều nhau tại mọi điểm.
Lấy $M(2; 3) \in d_1$ (vì $4\cdot 2 - 3\cdot 3 + 1 = 0$). Khoảng cách giữa $d_1$ và $d_2$ là:
$$d(M, d_2) = \frac{\lvert 4(2) - 3(3) - 9 \rvert}{\sqrt{4^2 + (-3)^2}} = \frac{\lvert -10 \rvert}{5} = 2.$$

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa góc 45 độ và hai đường phân giác vuông góc]({{ site.baseurl }}/public/images/chapter39/ex_39_03_angle_bisectors.svg)

Tìm tất cả các giá trị của tham số $m$ để hai đường thẳng $\Delta_1: 2x + y - 3 = 0$ và $\Delta_2: mx + 2y + 1 = 0$:
1. Song song với nhau;
2. Vuông góc với nhau;
3. Tạo với nhau một góc $45^\circ$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\Delta_1 \parallel \Delta_2 \iff \dfrac{m}{2} = \dfrac{2}{1} \ne \dfrac{1}{-3} \iff m = 4$.
2. $\Delta_1 \perp \Delta_2 \iff 2m + 1 \cdot 2 = 0 \iff m = -1$.
3. $\cos 45^\circ = \dfrac{\lvert 2m + 2 \rvert}{\sqrt{5}\sqrt{m^2 + 4}} = \dfrac{1}{\sqrt{2}}$.
   Bình phương hai vế và nhân chéo:
   $$2(2m + 2)^2 = 5(m^2 + 4) \iff 8(m^2 + 2m + 1) = 5m^2 + 20 \iff 3m^2 + 16m - 12 = 0.$$
   Giải phương trình bậc hai: $(3m - 2)(m + 6) = 0 \implies m = \dfrac{2}{3}$ hoặc $m = -6$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Để tính khoảng cách giữa hai đường thẳng song song $d_1: ax + by + c_1 = 0$ và $d_2: ax + by + c_2 = 0$, một bạn chọn lấy điểm $M \in d_1$ rồi tính $d(M, d_2)$, còn bạn khác đề xuất công thức rút gọn $d(d_1, d_2) = \dfrac{\lvert c_1 - c_2 \rvert}{\sqrt{a^2 + b^2}}$. Hãy chứng minh công thức rút gọn này luôn đúng, đồng thời cảnh báo điều kiện bắt buộc trước khi dùng nó!

<details markdown="1">
<summary>Đáp án</summary>

- **Chứng minh:** Lấy $M(x_0; y_0) \in d_1 \implies ax_0 + by_0 = -c_1$. Khi đó:
  $$d(M, d_2) = \frac{\lvert ax_0 + by_0 + c_2 \rvert}{\sqrt{a^2 + b^2}} = \frac{\lvert -c_1 + c_2 \rvert}{\sqrt{a^2 + b^2}} = \frac{\lvert c_1 - c_2 \rvert}{\sqrt{a^2 + b^2}}.$$
- **Cảnh báo bắt buộc:** Trước khi dùng công thức rút gọn, cặp hệ số $(a; b)$ trước $x$ và $y$ ở hai phương trình phải **giống hệt nhau**! Nếu một phương trình là $3x + 4y - 2 = 0$ và phương trình kia là $6x + 8y + 16 = 0$, phải chia phương trình sau cho $2$ thành $3x + 4y + 8 = 0$ rồi mới lấy $\lvert -2 - 8 \rvert / 5 = 2$.

</details>

### Bậc 5: Khám phá mở rộng

Cho hai đường thẳng cắt nhau $d_1: 3x + 4y - 2 = 0$ và $d_2: 5x - 12y + 4 = 0$. Điểm $M(x; y)$ nằm trên đường phân giác của góc tạo bởi $d_1$ và $d_2$ có tính chất là **cách đều** hai đường thẳng đó: $d(M, d_1) = d(M, d_2)$. Hãy thử viết phương trình biểu diễn điều kiện $d(M, d_1) = d(M, d_2)$ để khám phá cách tìm phương trình hai đường phân giác của góc tạo bởi hai đường thẳng cắt nhau!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính khoảng cách từ gốc toạ độ $O(0; 0)$ đến đường thẳng $d: 5x + 12y - 26 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$d(O, d) = \dfrac{\lvert -26 \rvert}{\sqrt{5^2 + 12^2}} = \dfrac{26}{13} = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Tính góc giữa hai đường thẳng $d_1: x + 2y - 1 = 0$ và $d_2: x - 3y + 5 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{n}_1 = (1; 2)$, $\vec{n}_2 = (1; -3)$.
$\cos\varphi = \dfrac{\lvert 1 \cdot 1 + 2 \cdot (-3) \rvert}{\sqrt{1 + 4}\sqrt{1 + 9}} = \dfrac{\lvert -5 \rvert}{\sqrt{5}\sqrt{10}} = \dfrac{5}{5\sqrt{2}} = \dfrac{\sqrt{2}}{2} \implies \varphi = 45^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Tính khoảng cách giữa hai đường thẳng song song $d_1: 3x + 4y - 2 = 0$ và $d_2: 3x + 4y + 8 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Lấy điểm $A(0; -2) \in d_2$ (vì $3(0) + 4(-2) + 8 = 0$).
Khoảng cách giữa $d_1$ và $d_2$ chính là $d(A, d_1) = \dfrac{\lvert 3(0) + 4(-2) - 2 \rvert}{\sqrt{3^2 + 4^2}} = \dfrac{10}{5} = 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Vị trí tương đối:** Giải hệ hai phương trình tổng quát; $\Delta_1 \perp \Delta_2 \iff a_1 a_2 + b_1 b_2 = 0$.
- **Góc giữa hai đường thẳng:** $\cos\varphi = \dfrac{\lvert a_1 a_2 + b_1 b_2 \rvert}{\sqrt{a_1^2 + b_1^2}\sqrt{a_2^2 + b_2^2}}$ ($\varphi \in [0^\circ; 90^\circ]$).
- **Khoảng cách từ $M(x_0; y_0)$ đến $\Delta: ax + by + c = 0$:** $d(M, \Delta) = \dfrac{\lvert ax_0 + by_0 + c \rvert}{\sqrt{a^2 + b^2}}$.

</div>
