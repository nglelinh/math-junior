---
layout: post
title: "Nhị thức Newton"
chapter: '40'
order: 3
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Công thức khai triển nhị thức Newton (a + b)^n với n = 4, 5, mối liên hệ với tam giác Pascal và tìm hệ số của x^k."
---

Ở lớp 8 ta đã quen thuộc với hằng đẳng thức $(a + b)^2 = a^2 + 2ab + b^2$ (hệ số $1, 2, 1$) và $(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$ (hệ số $1, 3, 3, 1$). Khi nâng lên luỹ thừa $4$, luỹ thừa $5$ hay bậc $n$ bất kì, các hệ số ấy không hề ngẫu nhiên mà chính là những con số **tổ hợp $C_n^k$** xếp thành bảng số huyền thoại mang tên **Tam giác Pascal**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết thành thạo công thức khai triển **nhị thức Newton** $(a + b)^n$ với $n = 4, 5$ và hiểu quy luật cho $n$ tổng quát;
- đọc nhanh các hệ số khai triển từ **tam giác Pascal**;
- xác định **số hạng tổng quát** $C_n^k a^{n-k}b^k$ để tìm hệ số của $x^k$ hoặc số hạng không chứa $x$ trong khai triển;
- vận dụng nhị thức Newton để tính tổng các hệ số tổ hợp và ước lượng giá trị luỹ thừa gần đúng.

</div>

## Bài toán mở đầu

Khi khai triển $(a + b)^4 = (a + b)(a + b)(a + b)(a + b)$ bằng cách nhân phân phối từng ngoặc, ta thu được các hệ số $1, 4, 6, 4, 1$ đứng trước $a^4, a^3b, a^2b^2, ab^3, b^4$. Trùng hợp thay, nếu tung một đồng xu cân đối $4$ lần liên tiếp, số kết quả có $0, 1, 2, 3, 4$ lần mặt ngửa cũng lần lượt là $1, 4, 6, 4, 1$!

**Câu hỏi:** Tại sao các hệ số trong khai triển đại số $(a + b)^n$ lại trùng khớp hoàn toàn với các số tổ hợp $C_n^k$ ở bài học trước và với các hàng của Tam giác Pascal?

## Trực giác và Khám phá

Hãy nhìn vào tích của $n$ dấu ngoặc giống hệt nhau:

$$(a + b)^n = \underbrace{(a + b)(a + b)\cdots(a + b)}_{n \text{ dấu ngoặc}}.$$

Theo quy tắc nhân đa thức, mỗi số hạng khi phá ngoặc được tạo ra bằng cách **chọn đúng $1$ chữ ($a$ hoặc $b$) từ mỗi dấu ngoặc** rồi nhân lại với nhau. Muốn thu được đơn thức $a^{n-k}b^k$, ta phải chọn lấy chữ $b$ ở đúng **$k$ dấu ngoặc** trong $n$ dấu ngoặc (còn lại $n - k$ dấu ngoặc tự động lấy chữ $a$).

Số cách chọn $k$ dấu ngoặc từ $n$ dấu ngoặc (không phân biệt thứ tự) chính là **$C_n^k$**! Vì vậy khi gom các đơn thức đồng dạng $a^{n-k}b^k$, hệ số đứng trước nó bắt buộc phải bằng $C_n^k$. Đó chính là lí do đại số và tổ hợp gặp nhau đẹp đẽ tại định lí Nhị thức Newton.

Hãy kéo thanh trượt bậc $n$ từ $1$ đến $5$ trong mô phỏng dưới đây để thấy từng hàng mới của Tam giác Pascal được cộng từ hai số ngay phía trên nó và tự động ghép thành công thức $(a + b)^n$:

{% include interactive-frame.html path="interactives/chapter40/combinatorics-tree.html" title="Minh hoạ: Tam giác Pascal và nhị thức Newton" description="Quan sát tam giác Pascal và khai triển nhị thức Newton theo bậc n." height="280px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức nhị thức Newton).** Với mọi số nguyên dương $n \in \mathbb{N}^*$:

$$(a + b)^n = C_n^0 a^n + C_n^1 a^{n-1} b + C_n^2 a^{n-2} b^2 + \ldots + C_n^k a^{n-k} b^k + \ldots + C_n^n b^n = \sum_{k=0}^{n} C_n^k a^{n-k} b^k.$$

Đặc biệt trong chương trình Toán lớp 10 (với $n = 4$ và $n = 5$):
- $(a + b)^4 = a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4$.
- $(a + b)^5 = a^5 + 5a^4 b + 10a^3 b^2 + 10a^2 b^3 + 5ab^4 + b^5$.
</div>

<div class="textbook-statement" markdown="1">
**Quy luật cần nhớ về số hạng và dấu.**

- Khai triển $(a + b)^n$ có đúng **$n + 1$ số hạng**.
- Số hạng tổng quát (số hạng thứ $k + 1$, tính từ $k = 0$) là $T_{k+1} = C_n^k a^{n-k} b^k$.
- Trong mỗi số hạng, số mũ của $a$ giảm dần từ $n$ về $0$, số mũ của $b$ tăng dần từ $0$ lên $n$, và **tổng hai số mũ luôn bằng $n$**.
- Với $(a - b)^n = [a + (-b)]^n$, dấu các số hạng **đan xen `+ , - , + , - , ...`**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Quên luỹ thừa cả phần hệ số bên trong ngoặc:** Khi khai triển $(2x + 1)^5$, ở số hạng chứa $x^3$ phải viết $C_5^2 \cdot (2x)^3 \cdot 1^2 = 10 \cdot 8x^3 = 80x^3$; nhiều bạn viết $10 \cdot 2x^3 = 20x^3$ là sai!
- **Quên dấu âm của $b$:** Với $(x - 3)^5$, phải coi $b = -3$ nên $(-3)^k$ sẽ âm khi $k$ lẻ và dương khi $k$ chẵn.
- **Nhầm lẫn "số hạng" với "hệ số":** Đề hỏi **hệ số** của $x^3$ thì chỉ trả lời con số ($80$), không kèm $x^3$; còn hỏi **số hạng** chứa $x^3$ thì phải ghi đủ $80x^3$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khai triển trực tiếp nhị thức bậc $4$ và bậc $5$).** Khai triển các biểu thức sau:
a) $(2x - y)^4$; $\qquad$ b) $(x + 2)^5$.

*Lời giải.*

a) Áp dụng công thức $(a + b)^4$ với $a = 2x$ và $b = -y$:

$$(2x - y)^4 = (2x)^4 + 4(2x)^3(-y) + 6(2x)^2(-y)^2 + 4(2x)(-y)^3 + (-y)^4$$
$$= 16x^4 - 32x^3y + 24x^2y^2 - 8xy^3 + y^4.$$

b) Áp dụng công thức $(a + b)^5$ với $a = x$ và $b = 2$:

$$(x + 2)^5 = x^5 + 5x^4 \cdot 2 + 10x^3 \cdot 2^2 + 10x^2 \cdot 2^3 + 5x \cdot 2^4 + 2^5$$
$$= x^5 + 10x^4 + 40x^3 + 80x^2 + 80x + 32.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm hệ số của $x^k$ bằng số hạng tổng quát).** Tìm hệ số của $x^3$ trong khai triển của $(3x - 2)^5$.

*Lời giải.*

Số hạng tổng quát của khai triển $(3x - 2)^5$ là:

$$T_{k+1} = C_5^k (3x)^{5-k} (-2)^k = C_5^k \cdot 3^{5-k} \cdot (-2)^k \cdot x^{5-k}.$$

Để số hạng chứa $x^3$, ta cần $5 - k = 3 \iff k = 2$.

Khi đó số hạng tương ứng là:

$$C_5^2 \cdot 3^3 \cdot (-2)^2 \cdot x^3 = 10 \cdot 27 \cdot 4 \cdot x^3 = 1\,080x^3.$$

Vậy hệ số của $x^3$ là **$1\,080$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm số hạng không chứa $x$).** Tìm số hạng không chứa $x$ trong khai triển $\left(x + \dfrac{2}{x}\right)^4$ (với $x \neq 0$).

*Lời giải.*

Số hạng tổng quát là:

$$T_{k+1} = C_4^k x^{4-k} \left(\dfrac{2}{x}\right)^k = C_4^k \cdot 2^k \cdot x^{4 - 2k}.$$

Số hạng không chứa $x$ ứng với số mũ của $x$ bằng $0$:

$$4 - 2k = 0 \iff k = 2.$$

Thay $k = 2$ vào, ta được số hạng không chứa $x$ là $C_4^2 \cdot 2^2 = 6 \cdot 4 = 24$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Ước lượng gần đúng bằng nhị thức Newton).** Sử dụng khai triển nhị thức Newton của $(1 + 0{,}02)^4$ để tính giá trị $(1{,}02)^4$ và làm tròn đến hàng phần nghìn.

*Lời giải.*

Áp dụng khai triển $(1 + x)^4 = 1 + 4x + 6x^2 + 4x^3 + x^4$ với $x = 0{,}02$:

$$(1{,}02)^4 = 1 + 4(0{,}02) + 6(0{,}02)^2 + 4(0{,}02)^3 + (0{,}02)^4$$
$$= 1 + 0{,}08 + 0{,}0024 + 0{,}000032 + 0{,}00000016 = 1{,}08243216.$$

Làm tròn đến hàng phần nghìn ta được $(1{,}02)^4 \approx 1{,}082$.
</div>

## Ứng dụng

- **Tính nhanh tổng các số tổ hợp:** Bằng cách thay $a = 1, b = 1$ (hoặc $a = 1, b = -1$) vào $(a + b)^n$, ta chứng minh gọn các đẳng thức tổ hợp như $\sum_{k=0}^n C_n^k = 2^n$ (tổng số tập con của tập $n$ phần tử).
- **Tính xác suất phân phối nhị thức:** Trong $n$ lần thử độc lập (như tung đồng xu hoặc kiểm tra sản phẩm lỗi) với xác suất thành công $p$ và thất bại $q = 1 - p$, mỗi số hạng $C_n^k p^k q^{n-k}$ trong khai triển $(p + q)^n = 1$ chính là xác suất có đúng $k$ lần thành công!
- **Tính xấp xỉ trong tài chính và vật lí:** Khi tính lãi suất kép $(1 + r)^n$ với lãi suất $r$ nhỏ, chỉ cần giữ lại $2$–$3$ số hạng đầu của nhị thức Newton đã cho giá trị xấp xỉ rất sát.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tam giác Pascal và khai triển nhị thức Newton]({{ site.baseurl }}/public/images/chapter40/ex_40_03_pascal_newton.svg)

1. Khai triển $(x + 3)^4$.

<details markdown="1">
<summary>Đáp án</summary>

$$(x + 3)^4 = x^4 + 4x^3 \cdot 3 + 6x^2 \cdot 3^2 + 4x \cdot 3^3 + 3^4 = x^4 + 12x^3 + 54x^2 + 108x + 81.$$

</details>

2. Tìm hệ số của $x^2$ trong khai triển $(x - 3)^5$.

<details markdown="1">
<summary>Đáp án</summary>

Số hạng chứa $x^2$ ứng với $x^2(-3)^3$ (tức $k = 3$): $C_5^3 x^2 (-3)^3 = 10 \cdot (-27)x^2 = -270x^2$.
Vậy hệ số của $x^2$ là **$-270$**.

</details>

### Bậc 2: Hiểu khái niệm

1. Trong khai triển của $(2x - 1)^5$ thành đa thức theo luỹ thừa giảm dần của $x$, có tất cả bao nhiêu số hạng, và tổng tất cả các hệ số của đa thức đó bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

- Số số hạng của khai triển bậc $n = 5$ là $n + 1 = 6$ số hạng.
- Để tính tổng tất cả các hệ số của đa thức, ta thay $x = 1$: $(2 \cdot 1 - 1)^5 = 1^5 = 1$.

</details>

2. Một học sinh viết: *"Số hạng thứ $3$ trong khai triển $(a + b)^5$ (theo luỹ thừa giảm dần của $a$) là $C_5^3 a^2 b^3$."* Nhận định này đúng hay sai?

<details markdown="1">
<summary>Đáp án</summary>

**Sai.** Vì chỉ số $k$ bắt đầu từ $k = 0$ (ứng với số hạng thứ nhất $C_5^0 a^5$), nên số hạng thứ $3$ ứng với $k = 2$, tức là $C_5^2 a^3 b^2 = 10a^3b^2$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Tìm số hạng chứa $x^4$ trong khai triển $\left(2x^2 - \dfrac{1}{x}\right)^5$ (với $x \neq 0$).

<details markdown="1">
<summary>Đáp án</summary>

Số hạng tổng quát là:

$$T_{k+1} = C_5^k (2x^2)^{5-k} \left(-\dfrac{1}{x}\right)^k = C_5^k \cdot 2^{5-k} \cdot (-1)^k \cdot x^{10 - 3k}.$$

Cho $10 - 3k = 4 \iff 3k = 6 \iff k = 2$.
Số hạng chứa $x^4$ là $C_5^2 \cdot 2^3 \cdot (-1)^2 \cdot x^4 = 10 \cdot 8 \cdot x^4 = 80x^4$.

</details>

2. Chứng minh rằng $C_5^0 - C_5^1 + C_5^2 - C_5^3 + C_5^4 - C_5^5 = 0$, và từ đó suy ra $C_5^0 + C_5^2 + C_5^4 = C_5^1 + C_5^3 + C_5^5 = 16$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $a = 1, b = -1$ vào khai triển $(a + b)^5$:

$$(1 - 1)^5 = C_5^0 - C_5^1 + C_5^2 - C_5^3 + C_5^4 - C_5^5 \implies C_5^0 - C_5^1 + C_5^2 - C_5^3 + C_5^4 - C_5^5 = 0.$$

Chuyển vế các số hạng mang dấu trừ: $C_5^0 + C_5^2 + C_5^4 = C_5^1 + C_5^3 + C_5^5$.
Mà tổng cả $6$ số tổ hợp bằng $(1 + 1)^5 = 32$, nên mỗi tổng bằng $\dfrac{32}{2} = 16$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai cách tìm hệ số trong khai triển nhị thức Newton qua bảng sau:

| Phương pháp | Ưu điểm | Hạn chế |
| :--- | :--- | :--- |
| Tra hàng Tam giác Pascal | Không cần bấm máy tính $C_n^k$, nhìn trực quan với $n \le 5$ | Chậm và cồng kềnh nếu $n$ lớn hoặc chỉ cần tìm đúng $1$ số hạng |
| Dùng số hạng tổng quát $C_n^k a^{n-k}b^k$ | Tìm thẳng hệ số bất kì cho mọi $n$, rất mạnh với biểu thức có phân thức $x^{-1}$ | Cần cẩn thận xác định đúng $k$ và luỹ thừa hệ số |

Hãy cho biết: nếu chỉ cần tìm hệ số của $x^4$ trong $(2x^2 - \dfrac{1}{x})^5$, vì sao dùng số hạng tổng quát hiệu quả hơn viết cả $6$ số hạng của khai triển?

<details markdown="1">
<summary>Đáp án</summary>

Vì khi biểu thức bên trong có chứa các bậc khác nhau của $x$ (như $x^2$ và $x^{-1}$), số mũ của $x$ trong từng số hạng nhảy bậc không theo thứ tự $5, 4, 3, 2, 1, 0$. Viết công thức số hạng tổng quát $x^{10 - 3k}$ giúp giải phương trình $10 - 3k = 4$ để tìm ngay đúng $k = 2$, tiết kiệm thời gian và tránh nhầm lẫn.

</details>

### Bậc 5: Khám phá mở rộng

Nếu một ngân hàng trả lãi suất $1\%$ mỗi tháng ($r = 0{,}01$) theo thể thức lãi kép trong $5$ tháng, số tiền nhận được sau $5$ tháng gấp $(1 + 0{,}01)^5$ lần số tiền ban đầu. Dùng khai triển nhị thức Newton $(1 + r)^5$, hãy tính thử giá trị chính xác của $(1{,}01)^5$ và so sánh với cách tính lãi đơn $1 + 5 \cdot 0{,}01 = 1{,}05$ — phần chênh lệch "lãi mẹ đẻ lãi con" đến từ những số hạng nào trong khai triển?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Khai triển $(x - 2)^4$.

<details>
<summary>Đáp án</summary>

$(x - 2)^4 = x^4 - 4x^3 \cdot 2 + 6x^2 \cdot 2^2 - 4x \cdot 2^3 + 2^4 = x^4 - 8x^3 + 24x^2 - 32x + 16$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm hệ số của $x^3$ trong khai triển của $(2x + 1)^5$.

<details>
<summary>Đáp án</summary>

Số hạng tổng quát chứa $x^3$ ứng với $(2x)^3 \cdot 1^2$: hệ số tổ hợp là $C_5^2 = 10$ (hoặc $C_5^3 = 10$).
Số hạng đó là $10 \cdot (2x)^3 \cdot 1^2 = 10 \cdot 8x^3 = 80x^3$. Vậy hệ số của $x^3$ là **$80$**.

</details>

**Bài tập 3 (Vận dụng).** Tính tổng các hệ số: $S = C_5^0 + C_5^1 + C_5^2 + C_5^3 + C_5^4 + C_5^5$.

<details>
<summary>Đáp án</summary>

Thay $a = 1, b = 1$ vào khai triển $(a + b)^5$:
$S = (1 + 1)^5 = 2^5 = 32$. (Tổng quát: $\sum_{k=0}^n C_n^k = 2^n$, chính là tổng số tập con của một tập có $n$ phần tử!)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Công thức khai triển:** $(a + b)^n = \sum_{k=0}^n C_n^k a^{n-k}b^k$ có $n + 1$ số hạng; với $n = 4$ hệ số là $1, 4, 6, 4, 1$, với $n = 5$ là $1, 5, 10, 10, 5, 1$.
- **Số hạng tổng quát:** $T_{k+1} = C_n^k a^{n-k} b^k$ (tính từ $k = 0$).
- **Mẹo tính tổng hệ số:** Thay $x = 1$ (tổng tất cả hệ số) hoặc $x = -1$ (tổng đan dấu).
</div>
