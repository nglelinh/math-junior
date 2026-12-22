---
layout: post
title: "Dấu của tam thức bậc hai và bất phương trình bậc hai"
chapter: '38'
order: 3
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Định lí về dấu của tam thức bậc hai f(x) = ax² + bx + c đọc trực tiếp từ đồ thị parabola và cách giải bất phương trình bậc hai."
---

Muốn biết khi nào $x^2 - 5x + 4 < 0$, ta không thể chuyển vế rồi chia cho $x$ như bất phương trình bậc nhất. Thay vào đó, chỉ cần nhìn vào hình ảnh đồ thị parabola $y = x^2 - 5x + 4$: phần đồ thị nằm **phía trên** trục hoành có $y > 0$, phần nằm **phía dưới** có $y < 0$! Quy tắc **"Trong trái, ngoài cùng"** chính là bản tóm tắt ngắn gọn và chính xác cho hiện tượng hình học này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và vận dụng **định lí về dấu của tam thức bậc hai** $f(x) = ax^2 + bx + c$ ($a \neq 0$) theo ba trường hợp của $\Delta$;
- giải thành thạo **bất phương trình bậc hai** một ẩn và các bất phương trình quy về bậc hai;
- tìm điều kiện của tham số $m$ để tam thức bậc hai luôn dương hoặc luôn âm trên $\mathbb{R}$.

</div>

## Bài toán mở đầu

Một quả pháo hoa nhỏ được bắn thẳng đứng lên từ mặt đất với phương trình độ cao $h(t) = -5t^2 + 20t$ (mét), trong đó $t \ge 0$ là thời gian tính bằng giây. Một thiết bị quay phim được đặt ở độ cao $15\text{ m}$ chỉ ghi hình được khi quả pháo bay ở độ cao từ $15\text{ m}$ trở lên, tức là $-5t^2 + 20t \ge 15$.

**Câu hỏi:** Trong khoảng thời gian nào ($t$ từ mấy giây đến mấy giây) quả pháo nằm trong tầm ghi hình của máy quay? Và nếu thay điều kiện thành "bay cao hơn $25\text{ m}$", tại sao bất phương trình $-5t^2 + 20t > 25$ lại vô nghiệm?

## Trực giác và Khám phá

Để hiểu hoàn toàn dấu của tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \neq 0$), ta chỉ cần liên hệ trực tiếp với hình dáng của **đồ thị parabola** $y = ax^2 + bx + c$:

1. **Khi $\Delta < 0$:** Phương trình $f(x) = 0$ vô nghiệm, nghĩa là parabola **không cắt trục hoành** $Ox$. Toàn bộ parabola nằm hẳn về một phía của trục hoành:
   - Nếu $a > 0$ (bề lõm hướng lên): parabola nằm hoàn toàn **phía trên** $Ox \implies f(x) > 0$ với mọi $x \in \mathbb{R}$.
   - Nếu $a < 0$ (bề lõm hướng xuống): parabola nằm hoàn toàn **phía dưới** $Ox \implies f(x) < 0$ với mọi $x \in \mathbb{R}$.
2. **Khi $\Delta = 0$:** Parabola **tiếp xúc** với trục hoành tại đúng đỉnh $x_0 = -\dfrac{b}{2a}$. Mọi điểm khác đều nằm cùng phía với bề lõm, nên $f(x)$ cùng dấu với $a$ tại mọi $x \neq x_0$.
3. **Khi $\Delta > 0$:** Parabola **cắt trục hoành tại hai điểm phân biệt** $x_1 < x_2$:
   - **Ở hai đầu ngoài khoảng $(x_1; x_2)$**, hai nhánh parabola vươn theo hướng của hệ số $a$ (cùng dấu với $a$).
   - **Ở phần giữa $(x_1; x_2)$**, bụng parabola võng sang phía đối diện với hai nhánh ngoài (**trái dấu** với $a$).

Đó chính là nguồn gốc hình học của câu thần chú **"Trong trái, ngoài cùng"**!

<div class="content-box insight-box textbook-block" markdown="1">
**Ghi nhớ nhanh điều kiện tam thức không đổi dấu trên $\mathbb{R}$ (với $a \neq 0$):**
- $ax^2 + bx + c > 0 \;\forall x \in \mathbb{R} \iff \begin{cases} a > 0 \\ \Delta < 0 \end{cases}$ (với $\ge 0$ thì $\Delta \le 0$).
- $ax^2 + bx + c < 0 \;\forall x \in \mathbb{R} \iff \begin{cases} a < 0 \\ \Delta < 0 \end{cases}$ (với $\le 0$ thì $\Delta \le 0$).
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tam thức bậc hai và bất phương trình bậc hai).**
- **Tam thức bậc hai** đối với $x$ là biểu thức dạng $f(x) = ax^2 + bx + c$, trong đó $a, b, c$ là những số thực cho trước với **$a \neq 0$**.
- **Bất phương trình bậc hai** ẩn $x$ là bất phương trình có một trong các dạng $ax^2 + bx + c > 0$, $ax^2 + bx + c < 0$, $ax^2 + bx + c \ge 0$ hoặc $ax^2 + bx + c \le 0$ (với $a \neq 0$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu của tam thức bậc hai).** Cho tam thức bậc hai $f(x) = ax^2 + bx + c$ ($a \neq 0$) có biệt thức $\Delta = b^2 - 4ac$ (hoặc $\Delta' = b'^2 - ac$ với $b = 2b'$):
1. Nếu **$\Delta < 0$**: $f(x)$ **luôn cùng dấu với hệ số $a$** với mọi $x \in \mathbb{R}$.
2. Nếu **$\Delta = 0$**: $f(x)$ **cùng dấu với hệ số $a$** với mọi $x \neq -\dfrac{b}{2a}$, và $f\left(-\dfrac{b}{2a}\right) = 0$.
3. Nếu **$\Delta > 0$**: $f(x)$ có hai nghiệm phân biệt $x_1 < x_2$. Khi đó:
   - $f(x)$ **cùng dấu với $a$** trên hai khoảng $(-\infty; x_1)$ và $(x_2; +\infty)$;
   - $f(x)$ **trái dấu với $a$** trên khoảng $(x_1; x_2)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Quên xét trường hợp $a = 0$ khi hệ số bậc hai chứa tham số $m$:** Trong bài toán *"Tìm $m$ để $(m - 1)x^2 - 2(m - 1)x + 3 > 0$ với mọi $x \in \mathbb{R}$"*, nếu $m = 1$ thì biểu thức trở thành $3 > 0$ (luôn đúng!), nên $m = 1$ **là một giá trị nhận được** dù lúc đó biểu thức không còn là tam thức bậc hai nữa. Phải luôn xét riêng $a = 0$ trước khi dùng $\Delta$!
2. **Nhầm dấu ngoặc tròn và ngoặc vuông ở tập nghiệm:** Bất phương trình chặt ($> 0$ hoặc $< 0$) lấy khoảng ngoặc tròn; bất phương trình không chặt ($\ge 0$ hoặc $\le 0$) lấy đoạn/nửa khoảng ngoặc vuông tại các nghiệm $x_1, x_2$.
3. **Lẫn lộn khi $a < 0$:** Với $-x^2 + 5x - 6 \ge 0$, hệ số $a = -1 < 0$, nên phần **dương** ($> 0$, tức *trái dấu* với $a$) lại nằm **trong** khoảng hai nghiệm $[2; 3]$. (Hoặc có thể nhân cả hai vế với $-1$ và **đổi chiều** thành $x^2 - 5x + 6 \le 0$ để luôn đưa về $a > 0$ cho đỡ nhầm!)
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bất phương trình bậc hai với $a < 0$).** Giải bất phương trình: $-x^2 + 5x - 6 \ge 0$.

**Lời giải.** Xét tam thức $f(x) = -x^2 + 5x - 6$ có $a = -1 < 0$ và $\Delta = 5^2 - 4(-1)(-6) = 25 - 24 = 1 > 0$.
Phương trình $f(x) = 0$ có hai nghiệm phân biệt $x_1 = 2$ và $x_2 = 3$.
Áp dụng quy tắc "Trong trái, ngoài cùng" (với $a = -1 < 0$):
- Trong đoạn $[2; 3]$: $f(x) \ge 0$ (trái dấu với $a$ và bằng $0$ tại hai đầu mút).
- Ngoài đoạn $[2; 3]$: $f(x) < 0$ (cùng dấu với $a$).

Vậy tập nghiệm của bất phương trình là $S = [2; 3]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Xét dấu khi $\Delta \le 0$).** Giải các bất phương trình sau:
a) $3x^2 - 2x + 5 > 0$; $\qquad$ b) $-4x^2 + 4x - 1 \ge 0$.

**Lời giải.**
a) Tam thức $f(x) = 3x^2 - 2x + 5$ có $a = 3 > 0$ và $\Delta' = (-1)^2 - 3 \cdot 5 = -14 < 0$.
Do đó $f(x)$ luôn cùng dấu với $a$ (tức $f(x) > 0$) với mọi $x \in \mathbb{R}$. Tập nghiệm là $S = \mathbb{R}$.

b) Tam thức $g(x) = -4x^2 + 4x - 1$ có $a = -4 < 0$ và $\Delta' = 2^2 - (-4)(-1) = 0$, nghiệm kép $x_0 = \dfrac{1}{2}$.
Do đó $g(x) < 0$ với mọi $x \neq \dfrac{1}{2}$, và $g\left(\dfrac{1}{2}\right) = 0$.
Vậy bất phương trình $g(x) \ge 0$ chỉ có đúng một nghiệm là $S = \left\{\dfrac{1}{2}\right\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm tham số $m$ có xét trường hợp $a = 0$).** Tìm tất cả các giá trị của tham số $m$ để bất phương trình:

$$(m - 1)x^2 - 2(m - 1)x + 3 > 0$$

nghiệm đúng với mọi $x \in \mathbb{R}$.

**Lời giải.** Đặt $f(x) = (m - 1)x^2 - 2(m - 1)x + 3$.
- **Trường hợp 1 ($m - 1 = 0 \iff m = 1$):** Bất phương trình trở thành $0x^2 - 0x + 3 > 0 \iff 3 > 0$ (luôn đúng với mọi $x \in \mathbb{R}$). Vậy **$m = 1$ thoả mãn**.
- **Trường hợp 2 ($m - 1 \neq 0 \iff m \neq 1$):** Lúc này $f(x)$ là tam thức bậc hai. Để $f(x) > 0$ với mọi $x \in \mathbb{R}$, ta cần:

$$\begin{cases} a = m - 1 > 0 \\ \Delta' = [-(m - 1)]^2 - 3(m - 1) < 0 \end{cases} \iff \begin{cases} m > 1 \\ (m - 1)(m - 4) < 0 \end{cases} \iff \begin{cases} m > 1 \\ 1 < m < 4 \end{cases} \iff 1 < m < 4.$$

Hợp cả hai trường hợp lại, ta được $1 \le m < 4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải quyết Bài toán mở đầu — Ghi hình pháo hoa).** Giải bất phương trình $-5t^2 + 20t \ge 15$ và trả lời câu hỏi mở đầu.

**Lời giải.** Chuyển vế: $-5t^2 + 20t - 15 \ge 0$. Chia hai vế cho $-5 < 0$ (nhớ đổi chiều bất đẳng thức):

$$t^2 - 4t + 3 \le 0.$$

Tam thức $t^2 - 4t + 3$ có $a = 1 > 0$ và hai nghiệm $t_1 = 1, t_2 = 3$. Theo quy tắc "Trong trái, ngoài cùng", $t^2 - 4t + 3 \le 0 \iff 1 \le t \le 3$.
Vậy từ giây thứ $1$ đến giây thứ $3$ (trong suốt $2$ giây), quả pháo nằm ở độ cao từ $15\text{ m}$ trở lên.
Còn với điều kiện $> 25\text{ m}$: $-5t^2 + 20t - 25 > 0 \iff t^2 - 4t + 5 < 0$, nhưng $t^2 - 4t + 5$ có $\Delta' = 4 - 5 = -1 < 0$ và $a = 1 > 0$ nên luôn dương với mọi $t \in \mathbb{R}$ (vô nghiệm vì độ cao cực đại của pháo chỉ là $20\text{ m}$).
</div>

## Ứng dụng

Bất phương trình bậc hai và xét dấu tam thức bậc hai là công cụ giải quyết các bài toán "tìm ngưỡng an toàn" hoặc "khoảng sinh lời":

- **Kinh doanh (Ngưỡng có lãi):** Khi hàm lợi nhuận theo số lượng sản phẩm $x$ là một tam thức bậc hai $L(x) = ax^2 + bx + c$ ($a < 0$), giải bất phương trình $L(x) > 0$ cho biết khoảng sản lượng $[x_1; x_2]$ giúp doanh nghiệp có lãi.
- **Vật lí (Khoảng thời gian đạt độ cao hoặc tầm bắn):** Tính khoảng thời gian tên lửa hoặc vật ném xiên bay cao hơn một chướng ngại vật cho trước.
- **Tìm tập xác định của hàm số chứa căn bậc hai:** Hàm số dạng $y = \sqrt{ax^2 + bx + c}$ xác định khi và chỉ khi $ax^2 + bx + c \ge 0$ — tức quy trực tiếp về giải bất phương trình bậc hai!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa 3 trường hợp dấu tam thức bậc hai]({{ site.baseurl }}/public/images/chapter38/ex_38_03_quadratic_sign.svg)

**Bài 1.** Xét dấu của mỗi tam thức bậc hai sau:
a) $f(x) = x^2 - 7x + 10$; $\qquad$ b) $g(x) = -2x^2 + 3x - 5$.

<details markdown="1">
<summary>Đáp án</summary>

a) $f(x) = 0 \iff x = 2$ hoặc $x = 5$, có $a = 1 > 0$. Vậy $f(x) > 0$ khi $x \in (-\infty; 2) \cup (5; +\infty)$; $f(x) < 0$ khi $x \in (2; 5)$; $f(x) = 0$ tại $x \in \{2; 5\}$.
b) $g(x)$ có $a = -2 < 0$ và $\Delta = 9 - 40 = -31 < 0$, nên $g(x) < 0$ với mọi $x \in \mathbb{R}$.

</details>

**Bài 2.** Giải các bất phương trình bậc hai sau:
a) $3x^2 - 5x - 2 > 0$; $\qquad$ b) $-x^2 + 6x - 9 < 0$.

<details markdown="1">
<summary>Đáp án</summary>

a) Nghiệm của $3x^2 - 5x - 2 = 0$ là $x_1 = -\dfrac{1}{3}$ và $x_2 = 2$, $a = 3 > 0$. Tập nghiệm $S = \left(-\infty; -\dfrac{1}{3}\right) \cup (2; +\infty)$.
b) $-x^2 + 6x - 9 = -(x - 3)^2 < 0 \iff x \neq 3$. Tập nghiệm $S = \mathbb{R} \setminus \{3\}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Tìm tập xác định của hàm số $y = \sqrt{-x^2 + 4x + 5} + \dfrac{1}{\sqrt{x^2 - 4}}$.

<details markdown="1">
<summary>Đáp án</summary>

Điều kiện xác định:

$$\begin{cases} -x^2 + 4x + 5 \ge 0 \\ x^2 - 4 > 0 \end{cases} \iff \begin{cases} -1 \le x \le 5 \\ x < -2 \text{ hoặc } x > 2. \end{cases}$$

Giao hai tập nghiệm, ta được $2 < x \le 5$. Vậy tập xác định là $D = (2; 5]$.

</details>

**Bài 4.** Tìm các giá trị của $m$ để tam thức $f(x) = -x^2 + 2(m - 1)x - m^2 + 3$ luôn âm với mọi $x \in \mathbb{R}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $a = -1 < 0$ sẵn có, điều kiện $f(x) < 0 \;\forall x \in \mathbb{R}$ tương đương với $\Delta' < 0$:

$$(m - 1)^2 - (-1)(-m^2 + 3) < 0 \iff m^2 - 2m + 1 - m^2 + 3 < 0 \iff -2m + 4 < 0 \iff m > 2.$$

Vậy $m > 2$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho bất phương trình $(m + 1)x^2 - 2(m + 1)x + m - 2 \le 0$. Tìm tất cả các giá trị của $m$ để bất phương trình **vô nghiệm**.

<details markdown="1">
<summary>Đáp án</summary>

Bất phương trình $f(x) \le 0$ vô nghiệm khi và chỉ khi $f(x) > 0$ với mọi $x \in \mathbb{R}$.
- Nếu $m = -1$: $f(x) = -3 > 0$ (vô lí, khi đó $-3 \le 0$ nghiệm đúng với mọi $x$, không phải vô nghiệm).
- Nếu $m \neq -1$: ta cần $\begin{cases} m + 1 > 0 \\ \Delta' = (m + 1)^2 - (m + 1)(m - 2) < 0 \end{cases} \iff \begin{cases} m > -1 \\ 3(m + 1) < 0 \end{cases}$ (vô nghiệm vì $m > -1$ và $m < -1$ mâu thuẫn).
Vậy **không có giá trị $m$ nào** làm bất phương trình trên vô nghiệm!

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Để giải bất phương trình $\dfrac{x^2 - 4x + 3}{x - 2} \ge 0$, bạn Nam nhân chéo hai vế với $(x - 2)$ rồi viết thành $x^2 - 4x + 3 \ge 0 \implies S = (-\infty; 1] \cup [3; +\infty)$. Cách làm của bạn Nam mắc những sai lầm nghiêm trọng nào? Hãy giải lại cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Nam mắc **hai sai lầm**: (1) bỏ quên điều kiện mẫu $x \neq 2$, và (2) tự ý nhân hai vế với $(x - 2)$ mà không biết $(x - 2)$ âm hay dương (nếu $x - 2 < 0$ phải đổi chiều bất đẳng thức!).
**Lời giải đúng:** Lập bảng xét dấu cho tử $x^2 - 4x + 3$ (nghiệm $1; 3$) và mẫu $x - 2$ (nghiệm $2$):
- $x < 1$: tử $(+)$, mẫu $(-)$ $\implies$ thương $(-)$.
- $1 \le x < 2$: tử $(\le 0)$, mẫu $(-)$ $\implies$ thương $(\ge 0)$ (**nhận** $[1; 2)$).
- $2 < x < 3$: tử $(-)$, mẫu $(+)$ $\implies$ thương $(-)$.
- $x \ge 3$: tử $(\ge 0)$, mẫu $(+)$ $\implies$ thương $(\ge 0)$ (**nhận** $[3; +\infty)$).
Vậy tập nghiệm đúng là $S = [1; 2) \cup [3; +\infty)$.

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa đồ thị diện tích vườn chu vi 24m]({{ site.baseurl }}/public/images/chapter38/ex_38_03_garden_area.svg)

**Bài 7 (Câu hỏi mở).** Một mảnh vườn hình chữ nhật có chu vi cố định $24\text{ m}$. Gọi một cạnh là $x$ ($0 < x < 12$). Hãy thiết lập bất phương trình bậc hai để tìm các kích thước $x$ sao cho diện tích mảnh vườn **không nhỏ hơn $32\text{ m}^2$**, rồi kiểm tra xem có tồn tại kích thước nào để diện tích vượt quá $40\text{ m}^2$ không!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải bất phương trình: $x^2 - 6x + 8 < 0$.

<details>
<summary>Đáp án</summary>

Nghiệm của $x^2 - 6x + 8 = 0$ là $x_1 = 2, x_2 = 4$, có $a = 1 > 0$.
Trong khoảng $(2; 4)$ tam thức trái dấu với $a$ nên âm. Tập nghiệm $S = (2; 4)$.

</details>

**Bài tập 2 (Thông hiểu).** Giải bất phương trình: $2x^2 - 5x + 2 \ge 0$.

<details>
<summary>Đáp án</summary>

Hai nghiệm: $x_1 = \dfrac{1}{2}, x_2 = 2$; $a = 2 > 0$.
Ngoài khoảng hai nghiệm tam thức cùng dấu dương: $S = \left(-\infty; \dfrac{1}{2}\right] \cup [2; +\infty)$.

</details>

**Bài tập 3 (Vận dụng).** Tìm các giá trị của $m$ để $f(x) = x^2 - 2mx + m + 2 > 0$ với mọi $x \in \mathbb{R}$.

<details>
<summary>Đáp án</summary>

Vì $a = 1 > 0$ sẵn có, điều kiện là $\Delta' < 0 \iff (-m)^2 - 1 \cdot (m + 2) < 0 \iff m^2 - m - 2 < 0$.
Giải bất phương trình bậc hai biến $m$ (nghiệm $-1$ và $2$): $-1 < m < 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tam thức $f(x) = ax^2 + bx + c$ ($a \neq 0$): **$\Delta < 0$** $\implies$ luôn cùng dấu $a$; **$\Delta = 0$** $\implies$ cùng dấu $a$ trừ tại $-\dfrac{b}{2a}$; **$\Delta > 0$** $\implies$ **"Trong trái, ngoài cùng"**.
- $f(x) > 0 \;\forall x \in \mathbb{R} \iff a > 0$ và $\Delta < 0$ (luôn kiểm tra riêng trường hợp $a = 0$ nếu $a$ chứa tham số).
</div>
