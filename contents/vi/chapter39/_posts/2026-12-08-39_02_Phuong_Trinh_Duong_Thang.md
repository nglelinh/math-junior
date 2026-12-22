---
layout: post
title: "Phương trình đường thẳng trong mặt phẳng toạ độ"
chapter: '39'
order: 2
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Vector chỉ phương, vector pháp tuyến, phương trình tham số và phương trình tổng quát của đường thẳng."
---

Ở lớp 8–9 ta quen viết đường thẳng dưới dạng hàm số bậc nhất $y = ax + b$, nhưng dạng đó bất lực trước những đường thẳng đứng như $x = 2$. Bằng cách gắn cho đường thẳng một **vector chỉ phương** (chỉ hướng đi dọc theo đường) hoặc một **vector pháp tuyến** (vuông góc với đường), ta biểu diễn được trọn vẹn mọi đường thẳng trong mặt phẳng qua **phương trình tham số** và **phương trình tổng quát**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt **vector chỉ phương (VTCP)** $\vec{u}$ và **vector pháp tuyến (VTPT)** $\vec{n}$ của đường thẳng, cùng cách chuyển đổi qua lại $\vec{u} = (a; b) \leftrightarrow \vec{n} = (-b; a)$;
- viết **phương trình tham số** của đường thẳng khi biết một điểm đi qua và một VTCP;
- viết **phương trình tổng quát** của đường thẳng khi biết một điểm đi qua và một VTPT (hoặc qua $2$ điểm, hoặc theo đoạn chắn);
- chuyển đổi linh hoạt giữa phương trình tham số và phương trình tổng quát.

</div>

## Bài toán mở đầu

Một rô-bốt giao hàng di chuyển trên mặt sàn nhà xưởng $Oxy$ theo một quỹ đạo thẳng: ở thời điểm $t = 0$ (giây), rô-bốt xuất phát tại vị trí $M_0(2; -1)$ và cứ mỗi giây lại dịch chuyển thêm đúng một bước $\vec{u} = (3; 4)$. Cùng lúc đó, một cảm biến tường lại mô tả chính vạch kẻ đường thẳng đó bằng một điều kiện chặn: mọi điểm $M(x; y)$ nằm trên vạch đều thoả mãn $4x - 3y - 11 = 0$.

Tại sao một đường thẳng duy nhất lại có hai cách viết hoàn toàn khác nhau — một cách theo tham số thời gian $t$, một cách chỉ gồm $x$ và $y$ — và làm sao chuyển đổi qua lại giữa chúng?

**Câu hỏi:** Hai yếu tố hình học nào (điểm + vector) xác định duy nhất một đường thẳng trong mặt phẳng $Oxy$?

## Trực giác và Khám phá

Để xác định duy nhất một đường thẳng $\Delta$ trong mặt phẳng, ta chỉ cần biết **một điểm $M_0(x_0; y_0)$ mà nó đi qua** và **hướng của nó**. Có hai cách mô tả hướng của $\Delta$:

1. **Cho một vector $\vec{u} = (u_1; u_2) \ne \vec{0}$ nằm song song (hoặc trùng) với $\Delta$ (gọi là vector chỉ phương):**
   Điểm $M(x; y)$ nằm trên $\Delta$ khi và chỉ khi vector $\overrightarrow{M_0 M}$ cùng phương với $\vec{u}$, tức $\overrightarrow{M_0 M} = t\vec{u}$ với một số thực $t$ nào đó. Viết theo toạ độ, ta có ngay **phương trình tham số**:
   $$x = x_0 + u_1 t, \qquad y = y_0 + u_2 t.$$
   Khi $t$ chạy khắp $\mathbb{R}$, điểm $M$ quét trọn vẹn toàn bộ đường thẳng!

2. **Cho một vector $\vec{n} = (a; b) \ne \vec{0}$ vuông góc với $\Delta$ (gọi là vector pháp tuyến):**
   Điểm $M(x; y)$ nằm trên $\Delta$ khi và chỉ khi $\overrightarrow{M_0 M} \perp \vec{n}$, tức tích vô hướng $\vec{n} \cdot \overrightarrow{M_0 M} = 0$. Khai triển tích vô hướng, ta thu được **phương trình tổng quát**:
   $$a(x - x_0) + b(y - y_0) = 0 \iff ax + by + c = 0.$$

Vì VTCP $\vec{u}$ song song với $\Delta$ còn VTPT $\vec{n}$ vuông góc với $\Delta$, nên $\vec{u} \perp \vec{n}$. Nếu $\vec{u} = (a; b)$ thì chỉ cần đổi chỗ hai toạ độ và đổi dấu một toạ độ là ra $\vec{n} = (-b; a)$ hoặc $\vec{n} = (b; -a)$ (kiểm tra: $a(-b) + b(a) = 0$).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (VTCP và Phương trình tham số).** Vector $\vec{u} = (u_1; u_2) \neq \vec{0}$ có giá song song hoặc trùng với đường thẳng $\Delta$ gọi là **vector chỉ phương (VTCP)** của $\Delta$.

Đường thẳng $\Delta$ đi qua $M_0(x_0; y_0)$ và nhận $\vec{u} = (u_1; u_2)$ làm VTCP có **phương trình tham số**:

$$\begin{cases} x = x_0 + u_1 t \\ y = y_0 + u_2 t \end{cases} \quad (t \in \mathbb{R}).$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter39/39_02_duong_thang_oxy.svg' | relative_url }}" alt="Đường thẳng d trong Oxy với vector pháp tuyến n và chỉ phương u" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (VTPT và Phương trình tổng quát).** Vector $\vec{n} = (a; b) \neq \vec{0}$ có giá **vuông góc** với đường thẳng $\Delta$ gọi là **vector pháp tuyến (VTPT)** của $\Delta$.

Đường thẳng $\Delta$ đi qua $M_0(x_0; y_0)$ và nhận $\vec{n} = (a; b)$ làm VTPT có **phương trình tổng quát**:

$$a(x - x_0) + b(y - y_0) = 0 \iff ax + by + c = 0 \quad (a^2 + b^2 > 0).$$
</div>

<div class="textbook-statement" markdown="1">
**Các dạng phương trình đặc biệt thường dùng:**

- **Chuyển đổi VTCP $\leftrightarrow$ VTPT:** Nếu $\Delta$ có VTCP $\vec{u} = (u_1; u_2)$ thì có VTPT $\vec{n} = (-u_2; u_1)$ (hoặc $(u_2; -u_1)$), và ngược lại. Nếu $k \ne 0$ thì $k\vec{u}$ cũng là VTCP, $k\vec{n}$ cũng là VTPT.
- **Phương trình đường thẳng theo đoạn chắn:** Đường thẳng đi qua $A(a; 0)$ và $B(0; b)$ ($a, b \ne 0$) có phương trình:
  $$\frac{x}{a} + \frac{y}{b} = 1.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai lỗi sai hay mắc phải!**

1. **Nhầm VTCP với VTPT khi đọc phương trình $ax + by + c = 0$:** Bộ hệ số $(a; b)$ đứng trước $x, y$ trong phương trình tổng quát là **VTPT** $\vec{n} = (a; b)$, **không phải** VTCP! Muốn lấy VTCP phải đổi thành $\vec{u} = (-b; a)$ (hoặc $(b; -a)$).
2. **Quên đổi dấu một toạ độ khi chuyển $\vec{u} \leftrightarrow \vec{n}$:** Nhiều bạn chỉ đổi chỗ $(a; b)$ thành $(b; a)$ mà quên đổi dấu, dẫn đến tích vô hướng $ab + ba = 2ab \ne 0$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Viết phương trình tổng quát qua 2 điểm).** Viết phương trình tổng quát của đường thẳng $d$ đi qua hai điểm $A(1; 2)$ và $B(3; -4)$.

**Lời giải.**
- Đường thẳng $d$ nhận $\overrightarrow{AB} = (3 - 1;\; -4 - 2) = (2; -6)$ làm một VTCP. Chia cả hai toạ độ cho $2$, ta chọn VTCP gọn hơn là $\vec{u} = (1; -3)$.
- Đổi chỗ và đổi dấu một toạ độ, ta thu được một VTPT của $d$ là $\vec{n} = (3; 1)$ (vì $1 \cdot 3 + (-3) \cdot 1 = 0$).
- Phương trình tổng quát của $d$ đi qua $A(1; 2)$ là:
  $$3(x - 1) + 1(y - 2) = 0 \iff 3x + y - 5 = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chuyển từ phương trình tham số sang tổng quát).** Cho đường thẳng $\Delta$ có phương trình tham số $\begin{cases} x = -1 + 2t \\ y = 3 - 5t \end{cases}$ ($t \in \mathbb{R}$).
1. Viết phương trình tổng quát của $\Delta$.
2. Tìm toạ độ giao điểm của $\Delta$ với hai trục toạ độ $Ox, Oy$.

**Lời giải.**
1. Từ phương trình tham số, $\Delta$ đi qua $M_0(-1; 3)$ và có VTCP $\vec{u} = (2; -5)$.
   Suy ra $\Delta$ có VTPT $\vec{n} = (5; 2)$.
   Phương trình tổng quát của $\Delta$:
   $$5(x + 1) + 2(y - 3) = 0 \iff 5x + 2y - 1 = 0.$$
   *(Cách khác: khử $t$ bằng cách nhân phương trình đầu với $5$, phương trình sau với $2$ rồi cộng lại: $5x + 2y = -5 + 6 = 1$.)*
2. Giao điểm với $Ox$ ($y = 0$): $5x - 1 = 0 \implies x = \dfrac{1}{5}$, được điểm $\left(\dfrac{1}{5};\; 0\right)$.
   Giao điểm với $Oy$ ($x = 0$): $2y - 1 = 0 \implies y = \dfrac{1}{2}$, được điểm $\left(0;\; \dfrac{1}{2}\right)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Viết phương trình đường cao và đường trung tuyến trong tam giác).** Cho $\triangle ABC$ có $A(2; 4)$, $B(-1; 1)$, $C(5; 3)$. Viết phương trình tổng quát của đường cao $AH$ và đường trung tuyến $AM$.

**Lời giải.**
- **Đường cao $AH$:** Vì $AH \perp BC$ nên $AH$ nhận $\overrightarrow{BC} = (5 - (-1);\; 3 - 1) = (6; 2)$ làm VTPT. Rút gọn chia cho $2$, chọn $\vec{n} = (3; 1)$.
  Đường cao $AH$ đi qua $A(2; 4)$ nên có phương trình:
  $$3(x - 2) + 1(y - 4) = 0 \iff 3x + y - 10 = 0.$$
- **Đường trung tuyến $AM$:** Trung điểm $M$ của $BC$ có toạ độ $M\left(\dfrac{-1 + 5}{2};\; \dfrac{1 + 3}{2}\right) = (2; 2)$.
  Đường thẳng $AM$ đi qua $A(2; 4)$ và $M(2; 2)$ có VTCP $\overrightarrow{AM} = (0; -2)$, tức song song với trục tung $Oy$, nên có phương trình:
  $$x - 2 = 0 \quad (\text{hay } x = 2).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phương trình theo đoạn chắn).** Viết phương trình tổng quát của đường thẳng $d$ đi qua hai điểm $A(4; 0)$ và $B(0; -3)$.

**Lời giải.**
- Vì $d$ cắt trục $Ox$ tại $A(4; 0)$ và cắt trục $Oy$ tại $B(0; -3)$ nên áp dụng phương trình đoạn chắn:
  $$\frac{x}{4} + \frac{y}{-3} = 1.$$
- Quy đồng mẫu chung $12$ để đưa về dạng tổng quát:
  $$3x - 4y = 12 \iff 3x - 4y - 12 = 0.$$
</div>

## Ứng dụng

- **Mô phỏng quỹ đạo chuyển động thẳng (Phương trình tham số):** Trong lập trình game và điều khiển rô-bốt (như bài toán mở đầu), phương trình tham số $\begin{cases} x = x_0 + u_1 t \\ y = y_0 + u_2 t \end{cases}$ cho biết chính xác vị trí $(x; y)$ của vật thể tại mọi thời điểm $t$, đồng thời $\vec{u} = (u_1; u_2)$ chính là vector vận tốc!
- **Phân loại dữ liệu bằng đường thẳng phân tách (Phương trình tổng quát):** Trong trí tuệ nhân tạo (thuật toán Perceptron / SVM tuyến tính), ranh giới phân chia hai nhóm điểm dữ liệu trên mặt phẳng là một đường thẳng $ax + by + c = 0$: chỉ cần thay toạ độ điểm mới vào vế trái $ax_0 + by_0 + c$, xét dấu dương hay âm là máy tính biết ngay điểm đó nằm về phía nào của ranh giới.
- **Kẻ đường đồng mức và thiết kế CAD:** Phần mềm vẽ kĩ thuật lưu trữ các đoạn thẳng bằng hai đầu mút (VTCP) và tự động dựng các đường vuông góc hoặc song song bằng cách hoán đổi VTCP và VTPT.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa vectơ pháp tuyến n và đường thẳng đứng x = 5]({{ site.baseurl }}/public/images/chapter39/ex_39_02_line_normal.svg)

Viết phương trình tổng quát của đường thẳng $d$ đi qua điểm $M(3; -2)$ và nhận $\vec{n} = (4; -1)$ làm vector pháp tuyến. Đường thẳng $d$ có đi qua điểm $N(2; -6)$ không?

<details markdown="1">
<summary>Đáp án</summary>

- Phương trình tổng quát của $d$: $4(x - 3) - 1(y + 2) = 0 \iff 4x - y - 14 = 0$.
- Thay toạ độ $N(2; -6)$ vào vế trái: $4(2) - (-6) - 14 = 8 + 6 - 14 = 0$. Vậy $N \in d$.

</details>

### Bậc 2: Hiểu khái niệm

Cho đường thẳng $\Delta$ có phương trình $x = 5$ (đường thẳng đứng). Hãy chỉ ra một điểm thuộc $\Delta$, một vector chỉ phương và một vector pháp tuyến của $\Delta$, rồi cho biết $\Delta$ có viết được dưới dạng $y = ax + b$ không.

<details markdown="1">
<summary>Đáp án</summary>

- Một điểm thuộc $\Delta$: $M(5; 0)$.
- Viết lại thành $1\cdot x + 0\cdot y - 5 = 0$, suy ra VTPT $\vec{n} = (1; 0)$ và VTCP $\vec{u} = (0; 1)$.
- Không thể viết dưới dạng $y = ax + b$ vì đường thẳng song song với trục $Oy$ (với $x = 5$, có vô số giá trị $y$ tương ứng nên không phải là hàm số theo $x$).

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa đường thẳng chắn trục qua trung điểm và đường trung trực AB]({{ site.baseurl }}/public/images/chapter39/ex_39_02_midpoint_intercept.svg)

Viết phương trình tổng quát của đường thẳng $\Delta$ đi qua $M(2; 1)$ và cắt hai tia $Ox, Oy$ tại hai điểm $A, B$ sao cho $M$ là trung điểm của đoạn $AB$.

<details markdown="1">
<summary>Đáp án</summary>

- Gọi $A(a; 0) \in Ox$ và $B(0; b) \in Oy$ ($a, b > 0$).
- Vì $M(2; 1)$ là trung điểm của $AB$ nên:
  $$\frac{a + 0}{2} = 2 \implies a = 4, \qquad \frac{0 + b}{2} = 1 \implies b = 2.$$
- Áp dụng phương trình đoạn chắn qua $A(4; 0)$ và $B(0; 2)$:
  $$\frac{x}{4} + \frac{y}{2} = 1 \iff x + 2y - 4 = 0.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi cho trước phương trình tổng quát $ax + by + c = 0$ ($a, b \ne 0$), làm thế nào để chuyển nhanh sang **phương trình tham số**? Một bạn chọn $x = t$ rồi rút $y = -\dfrac{a}{b}t - \dfrac{c}{b}$, còn bạn khác lại tìm một điểm đẹp $(x_0; y_0)$ thuộc đường thẳng và dùng VTCP $\vec{u} = (-b; a)$. So sánh ưu nhược điểm của hai cách này.

<details markdown="1">
<summary>Đáp án</summary>

- **Cách 1** ($x = t, y = -\frac{a}{b}t - \frac{c}{b}$) luôn làm nhanh theo công thức, nhưng có nhược điểm là thường xuất hiện phân số nếu $b$ không chia hết $a$ và $c$, và không dùng được khi $b = 0$.
- **Cách 2** (chọn điểm nguyên $(x_0; y_0)$ nếu có và dùng $\vec{u} = (-b; a)$) giúp biểu thức tham số **đẹp, không chứa phân số**, đồng thời áp dụng được cho mọi đường thẳng kể cả khi $a = 0$ hoặc $b = 0$.

</details>

### Bậc 5: Khám phá mở rộng

Một đường thẳng $d$ có hệ số góc $k$ (viết dạng $y = kx + m$) sẽ có VTCP là $\vec{u} = (1; k)$. Nếu hai đường thẳng $y = k_1 x + m_1$ và $y = k_2 x + m_2$ vuông góc với nhau, hãy dùng điều kiện tích vô hướng $\vec{u}_1 \cdot \vec{u}_2 = 0$ của hai VTCP để chứng minh lại công thức quen thuộc ở lớp 9: $k_1 \cdot k_2 = -1$!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho đường thẳng $\Delta: 2x - 5y + 7 = 0$. Hãy chỉ ra một vector pháp tuyến và một vector chỉ phương của $\Delta$.

<details markdown="1">
<summary>Đáp án</summary>

VTPT: $\vec{n} = (2; -5)$. VTCP: $\vec{u} = (5; 2)$.

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình tham số của đường thẳng đi qua $M(2; -1)$ và nhận $\vec{u} = (3; 4)$ làm vector chỉ phương.

<details markdown="1">
<summary>Đáp án</summary>

$\begin{cases} x = 2 + 3t \\ y = -1 + 4t \end{cases}$ ($t \in \mathbb{R}$).

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình tổng quát của đường trung trực đoạn thẳng $AB$ với $A(1; 3)$ và $B(5; 1)$.

<details markdown="1">
<summary>Đáp án</summary>

Trung điểm của $AB$ là $I(3; 2)$. Đường trung trực đi qua $I(3; 2)$ và nhận $\overrightarrow{AB} = (4; -2)$ làm VTPT (rút gọn $\vec{n} = (2; -1)$).
Phương trình: $2(x - 3) - 1(y - 2) = 0 \iff 2x - y - 4 = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Phương trình tham số** dùng một điểm $M_0(x_0; y_0)$ và **VTCP** $\vec{u} = (u_1; u_2)$: $\begin{cases} x = x_0 + u_1 t \\ y = y_0 + u_2 t \end{cases}$.
- **Phương trình tổng quát** dùng một điểm $M_0(x_0; y_0)$ và **VTPT** $\vec{n} = (a; b)$: $a(x - x_0) + b(y - y_0) = 0 \iff ax + by + c = 0$.
- Chuyển đổi nhanh: $\vec{u} = (u_1; u_2) \leftrightarrow \vec{n} = (-u_2; u_1)$.

</div>
