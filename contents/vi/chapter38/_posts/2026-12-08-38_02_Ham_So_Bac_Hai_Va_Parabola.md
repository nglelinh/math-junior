---
layout: post
title: "Hàm số bậc hai và parabola"
chapter: '38'
order: 2
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Đỉnh, trục đối xứng, chiều biến thiên, cách vẽ parabola và ứng dụng cổng parabol trong thực tế."
---

Khi đá một quả bóng lên cao, phun một tia nước từ vòi tưới cây, hoặc thiết kế một chiếc cầu vòm thép, đường cong xuất hiện trong tự nhiên và kĩ thuật gần như luôn là một **parabola** — đồ thị của hàm số bậc hai $y = ax^2 + bx + c$ ($a \neq 0$). Nắm được toạ độ đỉnh và bề lõm của parabola giúp ta giải quyết trọn vẹn cả bài toán vẽ đồ thị lẫn bài toán tìm giá trị lớn nhất, nhỏ nhất.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định toạ độ **đỉnh**, **trục đối xứng** và hướng **bề lõm** của parabola $y = ax^2 + bx + c$ ($a \neq 0$);
- lập **bảng biến thiên** và vẽ chính xác đồ thị hàm số bậc hai;
- mô hình hoá bài toán thực tế về quỹ đạo ném, cổng vòm parabol hoặc tối ưu hoá lợi nhuận, diện tích bằng hàm số bậc hai.

</div>

## Bài toán mở đầu

Một cầu thủ đá một quả bóng từ độ cao $1{,}5\text{ m}$; chiều cao $h$ (mét) của quả bóng sau $t$ giây bay trên không được mô tả bởi công thức:

$$h(t) = -5t^2 + 20t + 1{,}5.$$

**Câu hỏi:** Quả bóng bay lên cao nhất tại thời điểm nào và đạt độ cao cực đại bao nhiêu mét? Tại sao đường bay của quả bóng lại đối xứng nhau qua đúng thời điểm đạt đỉnh đó?

## Trực giác và Khám phá

Ở lớp 9, ta đã biết đồ thị của $y = ax^2$ là một parabola có đỉnh tại gốc $O(0; 0)$ và nhận trục tung $Oy$ ($x = 0$) làm trục đối xứng. Khi thêm $bx + c$ để thành $y = ax^2 + bx + c$ ($a \neq 0$), đồ thị thực chất **không bị biến dạng** mà chỉ bị **tịnh tiến** đến một đỉnh mới!

Thật vậy, bằng kĩ thuật **hoàn thành bình phương** (tách hằng đẳng thức), ta luôn viết được:

$$y = ax^2 + bx + c = a\left(x + \dfrac{b}{2a}\right)^2 - \dfrac{\Delta}{4a}, \qquad \Delta = b^2 - 4ac.$$

Hãy nhìn vào số hạng bình phương $a\left(x + \dfrac{b}{2a}\right)^2$:
- Vì $\left(x + \dfrac{b}{2a}\right)^2 \ge 0$ với mọi $x \in \mathbb{R}$ và chỉ bằng $0$ tại đúng $x = -\dfrac{b}{2a}$:
  - Nếu **$a > 0$**, số hạng này $\ge 0$, nên $y$ đạt **giá trị nhỏ nhất** bằng $-\dfrac{\Delta}{4a}$ tại $x = -\dfrac{b}{2a}$ (đỉnh ở dưới cùng, bề lõm hướng **lên trên**).
  - Nếu **$a < 0$**, số hạng này $\le 0$, nên $y$ đạt **giá trị lớn nhất** bằng $-\dfrac{\Delta}{4a}$ tại $x = -\dfrac{b}{2a}$ (đỉnh ở trên cùng, bề lõm hướng **xuống dưới**).
- Hơn nữa, nếu thay $x$ bởi hai giá trị đối xứng nhau qua $-\dfrac{b}{2a}$, biểu thức $\left(x + \dfrac{b}{2a}\right)^2$ cho cùng một kết quả, nên đồ thị đối xứng hoàn hảo qua đường thẳng thẳng đứng $x = -\dfrac{b}{2a}$.

Thử kéo ba thanh trượt $a, b, c$ dưới đây để thấy đỉnh màu đỏ, trục đối xứng nét đứt và các giao điểm với trục hoành thay đổi trực tiếp ra sao:

{% include interactive-frame.html path="interactives/chapter38/quadratic-graph.html" title="Minh hoạ: Đồ thị hàm số bậc hai y = ax² + bx + c" description="Điều chỉnh các hệ số a, b, c để quan sát đỉnh, trục đối xứng và số nghiệm." height="430px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm số bậc hai và các yếu tố của parabola).** **Hàm số bậc hai** là hàm số cho bởi công thức $y = ax^2 + bx + c$, trong đó $x$ là biến số, $a, b, c$ là các hằng số và **$a \neq 0$**.

Đồ thị của hàm số $y = ax^2 + bx + c$ ($a \neq 0$, $\Delta = b^2 - 4ac$) là một đường **parabola** có:
- **Đỉnh:** $I\left(-\dfrac{b}{2a};\, -\dfrac{\Delta}{4a}\right)$.
- **Trục đối xứng:** đường thẳng $x = -\dfrac{b}{2a}$.
- **Bề lõm:** hướng lên trên nếu $a > 0$; hướng xuống dưới nếu $a < 0$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Chiều biến thiên của hàm số bậc hai).** Xét hàm số $y = ax^2 + bx + c$ ($a \neq 0$) trên $\mathbb{R}$:
- **Trường hợp $a > 0$:** Hàm số **nghịch biến** trên $\left(-\infty; -\dfrac{b}{2a}\right)$ và **đồng biến** trên $\left(-\dfrac{b}{2a}; +\infty\right)$. Giá trị nhỏ nhất là $y_{\min} = -\dfrac{\Delta}{4a}$ tại $x = -\dfrac{b}{2a}$.
- **Trường hợp $a < 0$:** Hàm số **đồng biến** trên $\left(-\infty; -\dfrac{b}{2a}\right)$ và **nghịch biến** trên $\left(-\dfrac{b}{2a}; +\infty\right)$. Giá trị lớn nhất là $y_{\max} = -\dfrac{\Delta}{4a}$ tại $x = -\dfrac{b}{2a}$.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình 4 bước vẽ đồ thị parabola $y = ax^2 + bx + c$ ($a \neq 0$):**
1. Xác định **toạ độ đỉnh** $I\left(-\dfrac{b}{2a}; y_I\right)$ (tính $x_I = -\dfrac{b}{2a}$ rồi thay trực tiếp vào công thức hàm số để tìm $y_I$, nhanh hơn nhớ $-\dfrac{\Delta}{4a}$!).
2. Vẽ **trục đối xứng** $x = x_I$ bằng nét đứt.
3. Tìm thêm $2$–$4$ điểm phụ đối xứng nhau qua trục đối xứng (ví dụ giao với trục tung $(0; c)$ và điểm đối xứng $(2x_I; c)$; giao với trục hoành nếu nghiệm đẹp).
4. Vẽ đường cong parabola trơn tru đi qua đỉnh $I$ và các điểm vừa chấm, chú ý hướng bề lõm theo dấu của $a$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Nhầm dấu trừ trong công thức $x_I = -\dfrac{b}{2a}$:** Khi $b < 0$ (ví dụ $y = x^2 - 4x + 3$), cần viết $x_I = -\dfrac{-4}{2 \cdot 1} = +2$, rất nhiều bạn quên dấu trừ nên tính nhầm thành $-2$.
2. **Đỉnh không uốn cong trơn mà vẽ nhọn như hình chữ V:** Tại đỉnh $I$, parabola đổi chiều mượt mà và tiếp tuyến tại đỉnh nằm ngang, không được vẽ gấp khúc thành góc nhọn.
3. **Tìm cực trị trên đoạn $[u; v]$ mà bỏ qua việc kiểm tra $x_I \in [u; v]$:** Nếu $x_I$ nằm ngoài đoạn $[u; v]$ đang xét, hàm số đơn điệu trên cả đoạn đó nên giá trị lớn nhất/nhỏ nhất đạt tại hai đầu mút $u, v$ chứ không phải tại đỉnh $I$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khảo sát và tìm các yếu tố của parabola).** Xác định toạ độ đỉnh, trục đối xứng, chiều biến thiên và các giao điểm với trục toạ độ của hàm số $y = x^2 - 4x + 3$.

**Lời giải.**
- Hệ số $a = 1 > 0$: bề lõm hướng lên trên.
- Hoành độ đỉnh: $x_I = -\dfrac{-4}{2 \cdot 1} = 2$. Thay vào hàm số: $y_I = 2^2 - 4 \cdot 2 + 3 = -1$.
  Vậy đỉnh là $I(2; -1)$ và trục đối xứng là đường thẳng $x = 2$.
- Chiều biến thiên: hàm số **nghịch biến** trên $(-\infty; 2)$ và **đồng biến** trên $(2; +\infty)$; đạt giá trị nhỏ nhất $y_{\min} = -1$ tại $x = 2$.
- Giao với trục tung ($x = 0$): $y = 3 \implies$ điểm $(0; 3)$ (điểm đối xứng qua $x = 2$ là $(4; 3)$).
- Giao với trục hoành ($y = 0$): $x^2 - 4x + 3 = 0 \iff x = 1$ hoặc $x = 3 \implies$ hai điểm $(1; 0)$ và $(3; 0)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Mô hình cổng chào hình parabola).** Một cổng chào hình parabola có chiều rộng chân cổng là $8\text{ m}$ và chiều cao lớn nhất ở chính giữa là $4\text{ m}$. Chọn hệ trục toạ độ $Oxy$ sao cho chân cổng nằm trên trục $Ox$ tại $(-4; 0)$ và $(4; 0)$, còn đỉnh cổng ở $(0; 4)$. Hỏi một xe tải rộng $4\text{ m}$ đi chính giữa cổng muốn chui lọt thì chiều cao xe tối đa phải nhỏ hơn bao nhiêu mét?

**Lời giải.** Vì đỉnh của parabola nằm trên $Oy$ tại $I(0; 4)$, phương trình parabola có dạng $y = ax^2 + 4$ ($a < 0$).
Vì đồ thị đi qua chân cổng $(4; 0)$, thay $x = 4, y = 0$ vào:

$$0 = a \cdot 4^2 + 4 \implies 16a = -4 \implies a = -\dfrac{1}{4}.$$

Phương trình cổng là $y = -\dfrac{1}{4}x^2 + 4$.
Xe tải rộng $4\text{ m}$ đi chính giữa cổng sẽ chiếm khoảng $x \in [-2; 2]$. Tại hai mép xe $x = \pm 2$, chiều cao của cổng là:

$$y(2) = -\dfrac{1}{4} \cdot 2^2 + 4 = -1 + 4 = 3\text{ m}.$$

Vậy chiều cao xe tải phải nhỏ hơn $3\text{ m}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Giải quyết Bài toán mở đầu — Quỹ đạo bóng bay).** Chiều cao $h$ (mét) của quả bóng sau $t$ giây là $h(t) = -5t^2 + 20t + 1{,}5$ ($t \ge 0$). Tìm thời điểm bóng đạt độ cao lớn nhất và độ cao lớn nhất đó.

**Lời giải.** Hàm số có $a = -5 < 0$, nên đồ thị là parabola bề lõm quay xuống, đạt giá trị lớn nhất tại đỉnh:

$$t_I = -\dfrac{b}{2a} = -\dfrac{20}{2 \cdot (-5)} = 2\text{ (giây)}.$$

Thay $t = 2$ vào $h(t)$:

$$h_{\max} = h(2) = -5 \cdot 2^2 + 20 \cdot 2 + 1{,}5 = -20 + 40 + 1{,}5 = 21{,}5\text{ m}.$$

Vậy sau $2$ giây, quả bóng đạt độ cao lớn nhất là $21{,}5\text{ m}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm giá bán tối ưu hoá doanh thu).** Một cửa hàng bán áo thun nhận thấy nếu bán với giá $p$ (nghìn đồng/áo) thì số lượng áo bán được mỗi ngày là $q = 100 - 2p$ (với $0 < p < 50$). Cần đặt giá bán $p$ bằng bao nhiêu để doanh thu mỗi ngày $R(p) = p \cdot q$ đạt lớn nhất?

**Lời giải.** Doanh thu theo giá bán $p$ là:

$$R(p) = p(100 - 2p) = -2p^2 + 100p.$$

Đây là hàm số bậc hai có $a = -2 < 0, b = 100, c = 0$. Đỉnh đạt tại:

$$p_I = -\dfrac{100}{2 \cdot (-2)} = 25\text{ (nghìn đồng)}.$$

Khi đó doanh thu cực đại là $R(25) = -2(25)^2 + 100(25) = 1\,250$ (nghìn đồng).
Vậy đặt giá bán $25\,000$ đồng/áo cho doanh thu cao nhất ($1\,250\,000$ đồng/ngày).
</div>

## Ứng dụng

Parabola là một trong những đường cong xuất hiện dày đặc nhất trong tự nhiên và kĩ thuật:

- **Kĩ thuật cầu đường và Kiến trúc:** Cầu vòm thép, cổng chào, mái vòm nhà thi đấu thường dùng dáng parabol vì lực nén được phân bổ đều dọc theo cung vòm xuống hai mố cầu.
- **Quang học và Viễn thông (Chảo parabol):** Mọi tia sóng (hoặc ánh sáng) đi song song với trục đối xứng khi đập vào mặt gương hình parabol đều phản xạ hội tụ về **đúng một điểm** (tiêu điểm), nhờ đó chảo thu vệ tinh, kính thiên văn và đèn pha ô tô hoạt động cực kì hiệu quả.
- **Kinh tế học và Quản trị:** Doanh thu, lợi nhuận theo giá bán hoặc chi phí sản xuất thường tạo thành hàm bậc hai, giúp doanh nghiệp tìm ra "điểm tối ưu" thông qua toạ độ đỉnh parabola.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đỉnh và trục đối xứng parabol]({{ site.baseurl }}/public/images/chapter38/ex_38_02_parabola_vertex.svg)

**Bài 1.** Tìm toạ độ đỉnh, trục đối xứng và các khoảng đồng biến, nghịch biến của hàm số $y = 2x^2 - 8x + 3$.

<details markdown="1">
<summary>Đáp án</summary>

- $a = 2 > 0$: bề lõm hướng lên.
- $x_I = -\dfrac{-8}{2 \cdot 2} = 2$; $y_I = 2(2)^2 - 8(2) + 3 = -5$. Đỉnh $I(2; -5)$, trục đối xứng $x = 2$.
- Hàm số nghịch biến trên $(-\infty; 2)$ và đồng biến trên $(2; +\infty)$.

</details>

**Bài 2.** Tìm toạ độ giao điểm của parabola $(P): y = -x^2 + 2x + 3$ với trục tung $Oy$ và trục hoành $Ox$.

<details markdown="1">
<summary>Đáp án</summary>

- Giao với $Oy$ ($x = 0$): $y = 3 \implies (0; 3)$.
- Giao với $Ox$ ($y = 0$): $-x^2 + 2x + 3 = 0 \iff x^2 - 2x - 3 = 0 \iff x = -1$ hoặc $x = 3 \implies (-1; 0)$ và $(3; 0)$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Xác định hàm số bậc hai $y = ax^2 + bx + c$ biết đồ thị của nó có trục đối xứng là đường thẳng $x = 3$ và đi qua hai điểm $A(0; 4)$ và $B(1; -1)$.

<details markdown="1">
<summary>Đáp án</summary>

- Đi qua $A(0; 4) \implies c = 4$.
- Trục đối xứng $x = 3 \implies -\dfrac{b}{2a} = 3 \implies b = -6a$.
- Đi qua $B(1; -1) \implies a(1)^2 + b(1) + 4 = -1 \implies a + b = -5$.
Thay $b = -6a$: $a - 6a = -5 \implies -5a = -5 \implies a = 1 \implies b = -6$.
Vậy hàm số cần tìm là $y = x^2 - 6x + 4$.

</details>

**Bài 4.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y = x^2 - 2x - 3$ trên đoạn $[0; 4]$.

<details markdown="1">
<summary>Đáp án</summary>

Đỉnh của parabola là $x_I = -\dfrac{-2}{2 \cdot 1} = 1 \in [0; 4]$.
Tính giá trị tại đỉnh và hai đầu mút đoạn $[0; 4]$:
- $y(1) = 1 - 2 - 3 = -4$;
- $y(0) = -3$;
- $y(4) = 16 - 8 - 3 = 5$.
Vậy $y_{\min} = -4$ (tại $x = 1$) và $y_{\max} = 5$ (tại $x = 4$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho parabola $(P): y = ax^2 + bx + c$ ($a \neq 0$) đi qua $3$ điểm $A(0; 2)$, $B(1; 0)$ và $C(2; 0)$.
a) Tìm phương trình của $(P)$.
b) Chứng minh rằng đường thẳng $d: y = -x + 5$ cắt $(P)$ tại hai điểm phân biệt $M, N$ và tính độ dài đoạn $MN$.

<details markdown="1">
<summary>Đáp án</summary>

a) Đi qua $A(0; 2) \implies c = 2$.
Thay $B(1; 0)$ và $C(2; 0)$: $\begin{cases} a + b + 2 = 0 \\ 4a + 2b + 2 = 0 \end{cases} \iff \begin{cases} a + b = -2 \\ 2a + b = -1 \end{cases} \implies a = 1, b = -3$.
Vậy $(P): y = x^2 - 3x + 2$.

b) Phương trình hoành độ giao điểm của $d$ và $(P)$:

$$x^2 - 3x + 2 = -x + 5 \iff x^2 - 2x - 3 = 0.$$

Giải ra hai nghiệm phân biệt $x_1 = -1$ và $x_2 = 3$, suy ra $d$ cắt $(P)$ tại hai điểm phân biệt $M(-1; 6)$ và $N(3; 2)$.
Độ dài đoạn $MN$:

$$MN = \sqrt{(3 - (-1))^2 + (2 - 6)^2} = \sqrt{4^2 + (-4)^2} = \sqrt{32} = 4\sqrt{2}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

![Minh họa bẫy tìm giá trị nhỏ nhất khi đỉnh nằm ngoài đoạn]({{ site.baseurl }}/public/images/chapter38/ex_38_02_minmax_trap.svg)

**Bài 6.** Tìm giá trị nhỏ nhất của hàm số $y = x^2 - 6x + 10$ trên đoạn $[4; 7]$. Một bạn giải nhanh bằng cách lấy ngay tung độ đỉnh $y_I = 1$ rồi kết luận $y_{\min} = 1$. Cách làm đó đúng hay sai? Nếu sai, hãy chỉ ra lỗi và tìm kết quả đúng.

<details markdown="1">
<summary>Đáp án</summary>

**Sai.** Hoành độ đỉnh của parabola là $x_I = 3 \notin [4; 7]$. Trên đoạn $[4; 7]$, hàm số luôn đồng biến (vì $a = 1 > 0$ và $4 > 3$), nên giá trị nhỏ nhất đạt tại đầu mút trái $x = 4$:
$y_{\min} = y(4) = 4^2 - 6 \cdot 4 + 10 = 16 - 24 + 10 = 2$ (không phải $1$).

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa bài toán rào 40m lưới sát tường gạch]({{ site.baseurl }}/public/images/chapter38/ex_38_02_fence_wall.svg)

**Bài 7 (Câu hỏi mở).** Khi một vận động viên ném tạ hoặc bắn pháo hoa từ mặt đất với vận tốc ban đầu cố định, góc bắn $\alpha$ thay đổi sẽ tạo ra các quỹ đạo parabola khác nhau. Em hãy tìm hiểu xem trong Vật lí (bỏ qua sức cản không khí), góc bắn $\alpha$ bằng bao nhiêu độ thì tầm xa đạt lớn nhất, và vì sao đỉnh quỹ đạo luôn nằm đúng ở nửa tầm xa đó!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm toạ độ đỉnh và trục đối xứng của parabola $y = -2x^2 + 8x - 5$.

<details>
<summary>Đáp án</summary>

$x_I = -\dfrac{8}{2(-2)} = 2$, $y_I = -2(2)^2 + 8(2) - 5 = 3$. Vậy đỉnh $I(2; 3)$, trục đối xứng $x = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm hàm số bậc hai $y = ax^2 + bx + c$ biết đồ thị có đỉnh $I(1; -2)$ và đi qua điểm $A(3; 6)$.

<details>
<summary>Đáp án</summary>

Dùng dạng đỉnh $y = a(x - 1)^2 - 2$. Thay $A(3; 6)$: $6 = a(3 - 1)^2 - 2 = 4a - 2 \implies a = 2$.
Vậy $y = 2(x - 1)^2 - 2 = 2x^2 - 4x$.

</details>

**Bài tập 3 (Vận dụng).** Một người nông dân có $40\text{ m}$ lưới rào để quây thành một mảnh vườn hình chữ nhật sát một bức tường dài có sẵn (chỉ rào $3$ cạnh). Diện tích lớn nhất có thể quây được là bao nhiêu?

<details>
<summary>Đáp án</summary>

Gọi chiều rộng vuông góc tường là $x$ ($0 < x < 20$), khi đó chiều dài song song tường là $40 - 2x$.
Diện tích mảnh vườn: $S(x) = x(40 - 2x) = -2x^2 + 40x$.
Vì $a = -2 < 0$, diện tích đạt cực đại tại $x_I = -\dfrac{40}{2(-2)} = 10\text{ m}$, khi đó $S_{\max} = 10 \cdot (40 - 20) = 200\text{ m}^2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Parabola $y = ax^2 + bx + c$ ($a \neq 0$) có đỉnh $I\left(-\dfrac{b}{2a}; -\dfrac{\Delta}{4a}\right)$ và trục đối xứng $x = -\dfrac{b}{2a}$.
- $a > 0$: bề lõm hướng lên, nghịch biến trên $\left(-\infty; -\dfrac{b}{2a}\right)$, đồng biến trên $\left(-\dfrac{b}{2a}; +\infty\right)$, có $y_{\min}$ tại đỉnh.
- $a < 0$: bề lõm hướng xuống, đồng biến trên $\left(-\infty; -\dfrac{b}{2a}\right)$, nghịch biến trên $\left(-\dfrac{b}{2a}; +\infty\right)$, có $y_{\max}$ tại đỉnh.
</div>
