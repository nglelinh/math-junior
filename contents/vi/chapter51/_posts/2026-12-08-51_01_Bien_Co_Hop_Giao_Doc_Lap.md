---
layout: post
title: "Biến cố hợp, biến cố giao và biến cố độc lập"
chapter: '51'
order: 1
lang: vi
categories:
- chapter51
lesson_type: required
excerpt: "Định nghĩa biến cố hợp A ∪ B, biến cố giao AB, hai biến cố xung khắc và hai biến cố độc lập."
---

Một học sinh thi hai môn Toán và Tiếng Anh: gọi $A$ là biến cố *"Đỗ môn Toán"*, $B$ là biến cố *"Đỗ môn Tiếng Anh"*. Khi đó biến cố *"Đỗ ít nhất một môn"* chính là **biến cố hợp** $A \cup B$, còn *"Đỗ cả hai môn"* là **biến cố giao** $A \cap B$. Nếu kết quả thi môn Toán không ảnh hưởng gì tới xác suất đỗ Tiếng Anh, ta gọi $A$ và $B$ là hai **biến cố độc lập**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- biểu diễn và nhận biết **biến cố hợp ($A \cup B$)** và **biến cố giao ($AB$ hay $A \cap B$)** theo ngôn ngữ tập hợp;
- phân biệt rành mạch giữa **hai biến cố xung khắc** ($A \cap B = \varnothing$) và **hai biến cố độc lập** ($P(AB) = P(A) \cdot P(B)$);
- biểu diễn các biến cố phức tạp hơn qua phép hợp, giao và biến cố đối $\overline{A}, \overline{B}$.

</div>

## Bài toán mở đầu

Trong giờ thực hành xác suất, thầy giáo chuẩn bị hai trò chơi với bộ thẻ đánh số từ $1$ đến $10$:
- **Trò chơi 1:** Rút ngẫu nhiên $1$ thẻ. Xét $A$: *"Số trên thẻ là số chẵn"* và $B$: *"Số trên thẻ là số lẻ"*.
- **Trò chơi 2:** Rút ngẫu nhiên $1$ thẻ. Xét $C$: *"Số trên thẻ chia hết cho $2$"* và $D$: *"Số trên thẻ chia hết cho $5$"*.

Một bạn học sinh nhận xét: *"Ở Trò chơi 1, $A$ và $B$ hoàn toàn tách biệt nhau ($A \cap B = \varnothing$), nên chắc chắn $A$ và $B$ độc lập với nhau!"*

**Câu hỏi:** Nhận xét của bạn học sinh có đúng không? Khi $A$ xảy ra (rút được số chẵn), liệu xác suất xảy ra $B$ (rút được số lẻ) có giữ nguyên không hay bị thay đổi về $0$? Vậy "xung khắc" và "độc lập" khác nhau ở điểm chính nào?

## Trực giác và Khám phá

Đây là một trong những nhầm lẫn phổ biến nhất khi mới học xác suất lớp 11, nhưng chỉ cần hiểu qua **lược đồ Venn** và **thông tin điều kiện**, mọi thứ trở nên sáng tỏ ngay lập tức:

- **Xung khắc là "không đội trời chung":** Hai tập hợp $A$ và $B$ hoàn toàn tách rời ($A \cap B = \varnothing$). Nếu biết $A$ đã xảy ra, ta *lập tức biết chắc chắn* $B$ không thể xảy ra (xác suất của $B$ tụt từ $P(B)$ xuống $0$). Như vậy $A$ và $B$ **phụ thuộc cực mạnh** vào nhau theo kiểu loại trừ!
- **Độc lập là "không liên quan đến nhau":** Việc biết $A$ xảy ra hay không xảy ra **không cung cấp thêm bất kì manh mối nào** về khả năng xảy ra của $B$. Tỉ lệ của $B$ bên trong $A$ vẫn y hệt tỉ lệ của $B$ trong toàn bộ $\Omega$:
  $$\dfrac{n(AB)}{n(A)} = \dfrac{n(B)}{n(\Omega)} \iff P(AB) = P(A) \cdot P(B).$$

Nhờ phép thử trong **Trò chơi 2** ở bài toán mở đầu:
- $C = \{2; 4; 6; 8; 10\}$ chiếm $50\%$ không gian mẫu.
- Bên trong $C$, chỉ có số $10$ chia hết cho $5$ — chiếm đúng $1$ trên $5$ số, tức $20\%$, **bằng đúng tỉ lệ** của $D = \{5; 10\}$ trong toàn bộ $10$ thẻ ($2/10 = 20\%$)! Vì vậy $C$ và $D$ **độc lập**, dù chúng không hề tách rời ($CD = \{10\} \neq \varnothing$).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Biến cố hợp, biến cố giao và hai biến cố xung khắc).** Cho hai biến cố $A$ và $B$ cùng liên quan đến một phép thử trên không gian mẫu $\Omega$:
- **Biến cố hợp** của $A$ và $B$, kí hiệu $A \cup B$, là biến cố *"A hoặc B xảy ra"* (tức ít nhất một trong hai biến cố $A, B$ xảy ra).
- **Biến cố giao** của $A$ và $B$, kí hiệu $A \cap B$ hoặc $AB$, là biến cố *"Cả A và B cùng xảy ra"*.
- Hai biến cố $A$ và $B$ được gọi là **xung khắc** nếu chúng không bao giờ đồng thời xảy ra, tức là $A \cap B = \varnothing$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hai biến cố độc lập).** Hai biến cố $A$ và $B$ được gọi là **độc lập** với nhau nếu việc xảy ra hay không xảy ra của biến cố này không làm ảnh hưởng tới xác suất xảy ra của biến cố kia.

Trong mô hình xác suất, $A$ và $B$ độc lập khi và chỉ khi:
$$P(AB) = P(A) \cdot P(B).$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Đừng nhầm lẫn Xung khắc và Độc lập!**
- **Xung khắc** là khái niệm **tập hợp** ($A \cap B = \varnothing$): hai biến cố loại trừ lẫn nhau trên cùng một kết quả.
- **Độc lập** là khái niệm **xác suất** ($P(AB) = P(A)P(B)$): hai biến cố không ảnh hưởng đến nhau (phải có phần giao $AB \neq \varnothing$ nếu cả hai có xác suất dương!).
- Do đó, **hai biến cố có xác suất dương mà xung khắc thì không thể độc lập**!
</div>

| Tiêu chí | Hai biến cố xung khắc | Hai biến cố độc lập |
| :--- | :--- | :--- |
| Ý nghĩa trực quan | Loại trừ nhau (không cùng xảy ra) | Không ảnh hưởng nhau |
| Phần giao $A \cap B$ | Luôn bằng $\varnothing$ | Khác $\varnothing$ (nếu $P(A) > 0, P(B) > 0$) |
| Công thức kiểm tra | $A \cap B = \varnothing$ | $P(AB) = P(A) \cdot P(B)$ |
| Ví dụ tiêu biểu | Gieo $1$ xúc xắc: "ra chẵn" và "ra lẻ" | Tung $2$ đồng xu: "xu 1 Sấp" và "xu 2 Ngửa" |

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Xác định $A \cup B$, $AB$ và kiểm tra tính độc lập).** Gieo một con xúc xắc cân đối một lần. Gọi $A$: *"Số chấm xuất hiện là số chẵn"* và $B$: *"Số chấm xuất hiện nhỏ hơn hoặc bằng $3$"*.
a) Viết các tập hợp $A$, $B$, $A \cup B$ và $AB$.
b) Hai biến cố $A$ và $B$ có xung khắc không? Có độc lập không?

- **a)** Không gian mẫu $\Omega = \{1; 2; 3; 4; 5; 6\}$.
  Ta có $A = \{2; 4; 6\}$ và $B = \{1; 2; 3\}$.
  - Biến cố hợp: $A \cup B = \{1; 2; 3; 4; 6\}$.
  - Biến cố giao: $AB = \{2\}$.
- **b)**
  - Vì $AB = \{2\} \neq \varnothing$ nên $A$ và $B$ **không xung khắc**.
  - Ta có $P(A) = \dfrac{3}{6} = \dfrac{1}{2}$, $P(B) = \dfrac{3}{6} = \dfrac{1}{2}$, và $P(AB) = \dfrac{1}{6}$.
  - Vì $P(A) \cdot P(B) = \dfrac{1}{2} \cdot \dfrac{1}{2} = \dfrac{1}{4} \neq \dfrac{1}{6} = P(AB)$ nên $A$ và $B$ **không độc lập**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hai biến cố độc lập trên hai phép thử tách biệt).** Tung đồng thời $2$ đồng xu cân đối (đồng xu 1 và đồng xu 2). Gọi $A$: *"Đồng xu 1 ra mặt Ngửa"* và $B$: *"Hai đồng xu ra mặt giống nhau"*. Chứng minh $A$ và $B$ là hai biến cố độc lập.

- Không gian mẫu $\Omega = \{\text{SS, SN, NS, NN}\}$ ($n(\Omega) = 4$).
- Liệt kê các biến cố (kí hiệu chữ đầu là đồng xu 1, chữ sau là đồng xu 2):
  - $A = \{\text{NS, NN}\} \implies P(A) = \dfrac{2}{4} = \dfrac{1}{2}$.
  - $B = \{\text{SS, NN}\} \implies P(B) = \dfrac{2}{4} = \dfrac{1}{2}$.
  - $AB = \{\text{NN}\} \implies P(AB) = \dfrac{1}{4}$.
- Kiểm tra: $P(A) \cdot P(B) = \dfrac{1}{2} \cdot \dfrac{1}{2} = \dfrac{1}{4} = P(AB)$. Vậy $A$ và $B$ **độc lập**!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Biểu diễn biến cố phức tạp qua hợp, giao và biến cố đối).** Ba sinh viên A, B, C cùng đi thi lấy chứng chỉ. Gọi $E_1, E_2, E_3$ lần lượt là biến cố sinh viên A, B, C thi đạt. Hãy biểu diễn các biến cố sau theo $E_1, E_2, E_3$:
a) $M$: *"Cả ba sinh viên đều thi đạt"*.
b) $N$: *"Có ít nhất một sinh viên thi đạt"*.
c) $K$: *"Chỉ có duy nhất sinh viên A thi đạt"*.

- **a)** $M = E_1 E_2 E_3$ (giao của cả ba biến cố).
- **b)** $N = E_1 \cup E_2 \cup E_3$ (hợp của cả ba biến cố).
- **c)** A đạt, còn B và C đều không đạt: $K = E_1 \overline{E_2}\, \overline{E_3}$.
</div>

## Ứng dụng

Khái niệm hợp, giao và độc lập là ngôn ngữ thiết kế của nhiều hệ thống kĩ thuật và phân tích dữ liệu:
- **Độ tin cậy của hệ thống điện/mạng:**
  - Hệ thống mắc **nối tiếp** (muốn hoạt động thì mọi linh kiện đều phải chạy): biến cố hoạt động là **biến cố giao** $A \cap B$.
  - Hệ thống mắc **song song / dự phòng** (chỉ cần ít nhất một máy chủ chạy): biến cố hoạt động là **biến cố hợp** $A \cup B$.
- **Kiểm tra tính độc lập trong khoa học dữ liệu:** Trước khi kết luận hai yếu tố (ví dụ: giới tính và thói quen mua sản phẩm) có liên quan với nhau hay không, nhà phân tích kiểm tra xem tỉ lệ giao $P(AB)$ có xấp xỉ $P(A) \cdot P(B)$ hay lệch xa hẳn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ Venn phân biệt biến cố xung khắc và độc lập]({{ site.baseurl }}/public/images/chapter51/ex_51_01_venn_indep.svg)

**Bài 1.** Chọn ngẫu nhiên một số tự nhiên từ $1$ đến $12$. Gọi $A$: *"Số chia hết cho $3$"* và $B$: *"Số chia hết cho $4$"*. Tìm $A \cup B$, $AB$ và kiểm tra xem $A, B$ có xung khắc không, có độc lập không.

<details markdown="1">
<summary>Đáp án</summary>

- $\Omega = \{1; 2; \ldots; 12\}$ ($n(\Omega) = 12$).
- $A = \{3; 6; 9; 12\} \implies P(A) = \dfrac{4}{12} = \dfrac{1}{3}$.
- $B = \{4; 8; 12\} \implies P(B) = \dfrac{3}{12} = \dfrac{1}{4}$.
- $A \cup B = \{3; 4; 6; 8; 9; 12\}$; $AB = \{12\} \implies P(AB) = \dfrac{1}{12}$.
- Vì $AB \neq \varnothing$ nên $A$ và $B$ **không xung khắc**.
- Vì $P(A) \cdot P(B) = \dfrac{1}{3} \cdot \dfrac{1}{4} = \dfrac{1}{12} = P(AB)$ nên $A$ và $B$ **độc lập**.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Hai biến cố $A$ và $\overline{A}$ (biến cố đối của $A$) có xung khắc với nhau không? Hợp của chúng $A \cup \overline{A}$ là biến cố gì?

<details markdown="1">
<summary>Đáp án</summary>

- $A$ và $\overline{A}$ **luôn xung khắc** vì $A \cap \overline{A} = \varnothing$ (một kết quả không thể vừa thuộc $A$ vừa không thuộc $A$).
- Hợp $A \cup \overline{A} = \Omega$, đây là **biến cố chắc chắn**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Chứng minh rằng nếu hai biến cố $A$ và $B$ có $P(A) > 0$, $P(B) > 0$ và **xung khắc** với nhau thì chúng **không thể độc lập**.

<details markdown="1">
<summary>Đáp án</summary>

Vì $A$ và $B$ xung khắc nên $AB = \varnothing \implies P(AB) = 0$.
Mặt khác, vì $P(A) > 0$ và $P(B) > 0$ nên $P(A) \cdot P(B) > 0$.
Do đó $P(AB) = 0 \neq P(A) \cdot P(B)$, suy ra $A$ và $B$ **không thể độc lập**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Một người tung đồng xu $2$ lần và xét $A$: *"Lần 1 ra Ngửa"*, $B$: *"Lần 2 ra Ngửa"*. Một người khác rút lần lượt $2$ lá bài (không hoàn lại) từ bộ bài $52$ lá và xét $C$: *"Lá 1 là lá Át"*, $D$: *"Lá 2 là lá Át"*. Cặp biến cố nào độc lập, cặp nào không độc lập? Giải thích ngắn gọn.

<details markdown="1">
<summary>Đáp án</summary>

- **$A$ và $B$ độc lập:** Kết quả lần tung thứ nhất không làm thay đổi đồng xu cho lần tung thứ hai ($P(B) = 0{,}5$ luôn không đổi).
- **$C$ và $D$ không độc lập:** Vì rút *không hoàn lại*, nếu $C$ xảy ra (lá 1 đã là Át) thì trong $51$ lá còn lại chỉ còn $3$ lá Át (xác suất lá 2 là Át còn $\dfrac{3}{51}$); ngược lại nếu $C$ không xảy ra thì còn $4$ lá Át (xác suất là $\dfrac{4}{51}$). Việc $C$ xảy ra đã làm thay đổi xác suất của $D$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Nếu $A$ và $B$ là hai biến cố độc lập (tức $P(AB) = P(A) \cdot P(B)$), hãy thử chứng minh xem $A$ và biến cố đối $\overline{B}$ có độc lập với nhau không (gợi ý: viết $A = AB \cup A\overline{B}$ với $AB$ và $A\overline{B}$ xung khắc).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Gieo một con xúc xắc cân đối. Gọi $A$: *"Ra số chấm chẵn"*, $B$: *"Ra số chấm chia hết cho $3$"*. Viết tập hợp biến cố hợp $A \cup B$ và biến cố giao $AB$.

<details>
<summary>Đáp án</summary>

$A = \{2; 4; 6\}$, $B = \{3; 6\}$.
$A \cup B = \{2; 3; 4; 6\}$; $\;AB = \{6\}$. Vì $AB \neq \varnothing$ nên $A$ và $B$ không xung khắc.

</details>

**Bài tập 2 (Thông hiểu).** Hai xạ thủ A và B mỗi người bắn một viên đạn độc lập vào bia. Gọi $X$: *"Người A bắn trúng"*, $Y$: *"Người B bắn trúng"*. Biểu diễn biến cố *"Có đúng $1$ người bắn trúng bia"* theo $X, Y, \overline{X}, \overline{Y}$.

<details>
<summary>Đáp án</summary>

Biến cố đó là $(X\overline{Y}) \cup (\overline{X}Y)$ ("A trúng, B trượt" hoặc "A trượt, B trúng").

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên $1$ thẻ từ $10$ thẻ ghi số $1$ đến $10$. Gọi $A$: *"Số chia hết cho $2$"* và $B$: *"Số chia hết cho $5$"*. Kiểm tra xem $A$ và $B$ có độc lập không (dùng $P(AB) = P(A) \cdot P(B)$).

<details>
<summary>Đáp án</summary>

$A = \{2; 4; 6; 8; 10\} \implies P(A) = 0{,}5$.
$B = \{5; 10\} \implies P(B) = 0{,}2$.
$AB = \{10\} \implies P(AB) = 0{,}1$.
Vì $P(A) \cdot P(B) = 0{,}5 \cdot 0{,}2 = 0{,}1 = P(AB)$ nên $A$ và $B$ **độc lập**!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Biến cố hợp ($A \cup B$):** Ít nhất một trong hai biến cố xảy ra ("hoặc").
- **Biến cố giao ($AB$ hay $A \cap B$):** Cả hai biến cố cùng xảy ra ("và").
- **Xung khắc:** $A \cap B = \varnothing$ (loại trừ nhau). **Độc lập:** $P(AB) = P(A) \cdot P(B)$ (không ảnh hưởng nhau).
</div>
