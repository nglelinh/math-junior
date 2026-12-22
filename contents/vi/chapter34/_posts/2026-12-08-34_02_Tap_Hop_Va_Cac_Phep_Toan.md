---
layout: post
title: "Tập hợp và các phép toán trên tập hợp"
chapter: '34'
order: 2
lang: vi
categories:
- chapter34
lesson_type: required
excerpt: "Tập hợp con, hai tập hợp bằng nhau, các phép giao, hợp, hiệu, phần bù trên biểu đồ Venn và các tập con của R."
---

Mọi đối tượng trong toán học — từ tập nghiệm của một bất phương trình đến danh sách học sinh giỏi của một lớp — đều được tổ chức thành **tập hợp**. Bốn phép toán giao ($\cap$), hợp ($\cup$), hiệu ($\setminus$) và phần bù giúp ta gộp nhóm, lọc phần chung hoặc loại trừ phần tử một cách chính xác và gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- mô tả tập hợp bằng hai cách (liệt kê phần tử và chỉ ra tính chất đặc trưng), hiểu khái niệm tập rỗng $\varnothing$, tập con $A \subset B$ và hai tập hợp bằng nhau $A = B$;
- thực hiện thành thạo các phép toán **giao ($A \cap B$)**, **hợp ($A \cup B$)**, **hiệu ($A \setminus B$)** và **phần bù ($C_E A$)**;
- biểu diễn trên trục số và thực hiện phép toán trên các **khoảng, đoạn, nửa khoảng** của tập số thực $\mathbb{R}$;
- vận dụng biểu đồ Venn và công thức đếm $n(A \cup B)$ để giải các bài toán thực tế.

</div>

## Bài toán mở đầu

Trong đợt khảo sát câu lạc bộ ngoại khóa của lớp 10A (gồm $45$ học sinh), giáo viên chủ nhiệm thống kê được có $25$ bạn đăng kí câu lạc bộ Toán, $20$ bạn đăng kí câu lạc bộ Vật lí. Thoạt nhìn, $25 + 20 = 45$ vừa khít sĩ số lớp — nhưng thực tế có tới $10$ bạn đăng kí **cả hai** câu lạc bộ, nên một số bạn trong lớp vẫn chưa đăng kí câu lạc bộ nào!

**Câu hỏi:** Tại sao phép cộng thông thường $25 + 20$ lại bị "đếm dư" khi gộp hai nhóm đối tượng, và làm sao để mô tả chính xác phần chung, phần riêng cũng như các dải số liên tục trên trục số thực?

## Trực giác và Khám phá

Để làm việc với các nhóm phần tử mà không bị nhầm lẫn hay đếm lặp, các nhà toán học hình dung tập hợp qua hai công cụ trực quan:

- **Biểu đồ Venn (cho tập hợp hữu hạn):** Mỗi tập hợp là một vòng tròn khép kín. Khi hai vòng tròn $A$ và $B$ chồng lên nhau:
  - Phần **chồng lấn ở giữa** là **giao** ($A \cap B$): những phần tử thỏa mãn **cả** $A$ **và** $B$.
  - Toàn bộ **vùng phủ của cả hai vòng tròn** là **hợp** ($A \cup B$): những phần tử thuộc $A$ **hoặc** thuộc $B$. Nếu cộng $n(A) + n(B)$, phần giao ở giữa bị đếm $2$ lần, nên ta phải trừ đi $1$ lần $n(A \cap B)$.
  - Phần **trăng khuyết** chỉ thuộc $A$ mà không dính vào $B$ là **hiệu** ($A \setminus B$).
- **Trục số (cho tập con của $\mathbb{R}$):** Một khoảng hay đoạn số thực chứa vô số phần tử nên không thể liệt kê hết. Khi vẽ chúng lên trục số (dùng ngoặc vuông `[ ]` nếu lấy đầu mút, ngoặc tròn `( )` nếu bỏ đầu mút), các phép giao, hợp, hiệu trở thành thao tác nhìn trực tiếp phần chồng lên nhau hoặc phần bị cắt bỏ trên trục số!

Hãy bấm từng phép toán trong hình minh hoạ tương tác dưới đây để quan sát vùng phần tử tương ứng sáng lên mượt mà trên biểu đồ Venn:

{% include interactive-frame.html path="interactives/chapter34/venn-sets.html" title="Minh hoạ: Biểu đồ Venn các phép toán tập hợp" description="Xem trực quan vùng giao, hợp và hiệu của hai tập hợp A và B." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tập hợp, tập con và hai tập hợp bằng nhau).**

- Một **tập hợp** có thể được xác định bằng cách **liệt kê các phần tử** (ví dụ $A = \{1; 2; 3\}$) hoặc **chỉ ra tính chất đặc trưng** cho các phần tử (ví dụ $A = \{x \in \mathbb{N}^* \mid x \le 3\}$). Tập hợp không chứa phần tử nào gọi là **tập rỗng**, kí hiệu $\varnothing$.
- Nếu mọi phần tử của tập hợp $A$ đều là phần tử của tập hợp $B$ thì $A$ là một **tập con** của $B$, kí hiệu $A \subset B$ (hay $B \supset A$). Quy ước $\varnothing \subset A$ và $A \subset A$ với mọi tập hợp $A$.
- Khi $A \subset B$ và $B \subset A$, ta nói hai tập hợp $A$ và $B$ **bằng nhau**, kí hiệu $A = B$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Các phép toán trên tập hợp).** Cho hai tập hợp $A$ và $B$:

- **Giao của $A$ và $B$:** $A \cap B = \{x \mid x \in A \text{ và } x \in B\}$.
- **Hợp của $A$ và $B$:** $A \cup B = \{x \mid x \in A \text{ hoặc } x \in B\}$.
- **Hiệu của $A$ và $B$:** $A \setminus B = \{x \mid x \in A \text{ và } x \notin B\}$.
- **Phần bù:** Khi $A \subset E$, hiệu $E \setminus A$ gọi là **phần bù** của $A$ trong $E$, kí hiệu là $C_E A$.
</div>

<div class="textbook-statement" markdown="1">
**Các tập con thường dùng của $\mathbb{R}$.** Với $a < b$, ta có các kí hiệu khoảng, đoạn, nửa khoảng:

| Tên gọi | Kí hiệu | Tập hợp | Mô tả đầu mút |
| :--- | :--- | :--- | :--- |
| Khoảng | $(a; b)$ | $\{x \in \mathbb{R} \mid a < x < b\}$ | Không lấy $a$ và $b$ |
| Đoạn | $[a; b]$ | $\{x \in \mathbb{R} \mid a \le x \le b\}$ | Lấy cả $a$ và $b$ |
| Nửa khoảng | $[a; b)$ | $\{x \in \mathbb{R} \mid a \le x < b\}$ | Lấy $a$, không lấy $b$ |
| Nửa khoảng | $(a; b]$ | $\{x \in \mathbb{R} \mid a < x \le b\}$ | Không lấy $a$, lấy $b$ |
| Khoảng vô cực | $(a; +\infty)$ | $\{x \in \mathbb{R} \mid x > a\}$ | Không lấy $a$ |
| Nửa khoảng vô cực | $(-\infty; b]$ | $\{x \in \mathbb{R} \mid x \le b\}$ | Lấy $b$ |

</div>

<div class="textbook-theorem" markdown="1">
**Công thức tính số phần tử (Nguyên lí bù trừ cho $2$ tập hợp).** Với hai tập hợp hữu hạn $A$ và $B$, kí hiệu $n(A)$ là số phần tử của $A$, ta luôn có:

$$n(A \cup B) = n(A) + n(B) - n(A \cap B).$$

Đặc biệt, nếu $A$ và $B$ rời nhau ($A \cap B = \varnothing$) thì $n(A \cup B) = n(A) + n(B)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Đổi nhầm dấu ngoặc tại đầu mút khi lấy hiệu hoặc phần bù:** Khi tìm $A \setminus B$, phần tử bị bỏ đi là những phần tử thuộc $B$. Nếu đầu mút $b$ **thuộc** $B$ (ngoặc vuông `[`) thì sau khi bỏ $B$, $b$ bị loại nên kết quả dùng ngoặc tròn `)`. Ngược lại, nếu $b$ **không thuộc** $B$ (ngoặc tròn `(`) nhưng vẫn thuộc $A$, thì $b$ **không bị bỏ** và được giữ lại bằng ngoặc vuông `]`!
- **Nhầm lẫn kí hiệu $\in$ và $\subset$:** Phần tử dùng kí hiệu **thuộc** ($\in$, ví dụ $2 \in \{1; 2\}$), còn tập hợp dùng kí hiệu **tập con** ($\subset$, ví dụ $\{2\} \subset \{1; 2\}$). Tập rỗng là $\varnothing$, **không** viết $\{\varnothing\}$ khi muốn chỉ tập không có phần tử nào (vì $\{\varnothing\}$ là tập có $1$ phần tử!).
- **Quên vẽ trục số:** Tính nhẩm $A \cap B$ hay $A \setminus B$ trên các khoảng/đoạn rất dễ sót đầu mút; luôn phác nhanh trục số trước khi kết luận.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Viết tập hợp và kiểm tra tập con).** Cho hai tập hợp:
$A = \{x \in \mathbb{Z} \mid (x - 1)(x^2 - 4) = 0\}$ và $B = \{-2; 1; 2\}$.

- Giải phương trình $(x - 1)(x^2 - 4) = 0 \iff x = 1$ hoặc $x = 2$ hoặc $x = -2$. Vì cả ba giá trị đều là số nguyên, ta viết $A$ dưới dạng liệt kê:
  $$A = \{-2; 1; 2\}.$$
- So sánh với $B = \{-2; 1; 2\}$, mọi phần tử của $A$ đều thuộc $B$ và ngược lại, nên $A = B$.
- Các tập con của $A$ gồm $8$ tập hợp: $\varnothing$; $\{-2\}$, $\{1\}$, $\{2\}$; $\{-2; 1\}$, $\{-2; 2\}$, $\{1; 2\}$; và $\{-2; 1; 2\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Các phép toán trên tập hợp hữu hạn).** Cho tập vũ trụ $E = \{1; 2; 3; 4; 5; 6; 7; 8\}$, cùng hai tập con $A = \{1; 2; 3; 5; 7\}$ và $B = \{2; 4; 5; 6; 8\}$. Tìm $A \cap B$, $A \cup B$, $A \setminus B$ và $C_E A$.

- **Giao:** $A \cap B = \{2; 5\}$ (các phần tử có mặt ở cả $A$ và $B$).
- **Hợp:** $A \cup B = \{1; 2; 3; 4; 5; 6; 7; 8\} = E$.
- **Hiệu:** $A \setminus B = \{1; 3; 7\}$ (lấy các phần tử của $A$, bỏ đi $2$ và $5$ vì chúng nằm trong $B$).
- **Phần bù của $A$ trong $E$:** $C_E A = E \setminus A = \{4; 6; 8\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phép toán trên các khoảng, đoạn, nửa khoảng của $\mathbb{R}$).** Cho $A = [-2; 5)$ và $B = (1; 7]$. Tìm $A \cap B$, $A \cup B$, $A \setminus B$, $B \setminus A$ và $C_{\mathbb{R}} A$.

Biểu diễn $A$ và $B$ trên trục số theo thứ tự các mốc $-2 < 1 < 5 < 7$:
- **$A \cap B = (1; 5)$:** Phần chung nằm giữa $1$ và $5$. Vì $1 \notin B$ và $5 \notin A$, cả hai đầu mút đều không thuộc giao (ngoặc tròn).
- **$A \cup B = [-2; 7]$:** Lấy gộp từ đầu mút nhỏ nhất $-2$ (thuộc $A$) đến đầu mút lớn nhất $7$ (thuộc $B$).
- **$A \setminus B = [-2; 1]$:** Lấy phần thuộc $A$ nhưng bỏ đi phần $(1; 7]$. Vì số $1$ **không thuộc** $B$ mà vẫn thuộc $A$, nên $1$ **không bị bỏ** $\implies$ giữ lại bằng ngoặc vuông `]`!
- **$B \setminus A = [5; 7]$:** Lấy phần thuộc $B$ nhưng bỏ đi phần $[-2; 5)$. Vì số $5$ **không thuộc** $A$ mà vẫn thuộc $B$, nên $5$ được giữ lại bằng ngoặc vuông `[`!
- **$C_{\mathbb{R}} A = \mathbb{R} \setminus [-2; 5) = (-\infty; -2) \cup [5; +\infty)$.**
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm điều kiện của tham số).** Cho hai tập hợp $A = [m; m + 3]$ và $B = (1; 5)$. Tìm tất cả các giá trị thực của $m$ để $A \cap B = \varnothing$.

- Vẽ trên trục số: để đoạn $[m; m + 3]$ và khoảng $(1; 5)$ không có phần tử chung nào, toàn bộ đoạn $A$ phải nằm hẳn về bên trái điểm $1$ hoặc nằm hẳn về bên phải điểm $5$:
  - *Trường hợp 1 ($A$ nằm bên trái $B$):* Cần $m + 3 \le 1$ (chú ý dấu $=$ vẫn thỏa mãn vì $1 \notin B$ nên $[m; 1] \cap (1; 5) = \varnothing$) $\iff m \le -2$.
  - *Trường hợp 2 ($A$ nằm bên phải $B$):* Cần $m \ge 5$ (vì $5 \notin B$ nên $[5; 8] \cap (1; 5) = \varnothing$).
- Kết luận: $m \le -2$ hoặc $m \ge 5$.
</div>

## Ứng dụng

Các phép toán tập hợp là nền tảng của **truy vấn cơ sở dữ liệu (SQL)** và **phân tích dữ liệu khách hàng**:

- **Lọc dữ liệu trong phần mềm:** Khi bạn tìm kiếm sản phẩm trên một sàn thương mại điện tử với bộ lọc *"Giá từ $200\,000$ đến $500\,000$ đồng **VÀ** Đánh giá $\ge 4$ sao"*, hệ thống đang thực hiện phép **giao** ($A \cap B$) của hai tập sản phẩm. Khi chọn *"Thương hiệu X **HOẶC** Thương hiệu Y"*, đó là phép **hợp** ($C \cup D$). Trong ngôn ngữ SQL, các lệnh `INTERSECT`, `UNION` và `EXCEPT` tương ứng trực tiếp với $\cap$, $\cup$ và $\setminus$.
- **Thống kê khảo sát không trùng lặp:** Nhờ công thức $n(A \cup B) = n(A) + n(B) - n(A \cap B)$, các nhà phân tích thị trường biết chính xác tổng số khách hàng tiếp cận được qua hai kênh quảng cáo (Facebook và YouTube) sau khi loại bỏ nhóm người dùng xem trùng ở cả hai kênh.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ Venn và các phép toán tập hợp trên trục số]({{ site.baseurl }}/public/images/chapter34/ex_34_02_set_ops.svg)

**Câu 1.** Cho $A = \{x \in \mathbb{N} \mid x < 6\}$ và $B = \{2; 4; 6; 8\}$. Tìm $A \cap B$, $A \cup B$, $A \setminus B$ và $B \setminus A$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $A$ dưới dạng liệt kê: $A = \{0; 1; 2; 3; 4; 5\}$.
- $A \cap B = \{2; 4\}$.
- $A \cup B = \{0; 1; 2; 3; 4; 5; 6; 8\}$.
- $A \setminus B = \{0; 1; 3; 5\}$.
- $B \setminus A = \{6; 8\}$.

</details>

**Câu 2.** Cho $A = (-\infty; 4)$ và $B = [0; 6]$. Tìm $A \cap B$, $A \cup B$ và $A \setminus B$.

<details markdown="1">
<summary>Đáp án</summary>

- $A \cap B = [0; 4)$.
- $A \cup B = (-\infty; 6]$.
- $A \setminus B = (-\infty; 0)$ (vì $0 \in B$ nên bị loại khỏi $A \setminus B$).

</details>

### Bậc 2: Hiểu khái niệm

**Câu 3.** Trong các cách viết sau, cách viết nào đúng, cách viết nào sai? (Cho $A = \{1; 2; 3\}$)
a) $1 \in A$; $\quad$ b) $\{1\} \in A$; $\quad$ c) $\varnothing \subset A$; $\quad$ d) $2 \subset A$.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Đúng** ($1$ là phần tử của $A$).
- b) **Sai** ($\{1\}$ là tập hợp chứ không phải phần tử của $A$; phải viết $\{1\} \subset A$).
- c) **Đúng** (tập rỗng là tập con của mọi tập hợp).
- d) **Sai** ($2$ là phần tử, không phải tập hợp; phải viết $2 \in A$ hoặc $\{2\} \subset A$).

</details>

**Câu 4.** Nếu $A \cap B = A$ và $A \cup B = A$ thì có thể kết luận gì về mối quan hệ giữa hai tập hợp $A$ và $B$?

<details markdown="1">
<summary>Đáp án</summary>

- $A \cap B = A \iff A \subset B$.
- $A \cup B = A \iff B \subset A$.
Khi cả hai điều kiện cùng xảy ra, ta suy ra **$A = B$**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Một lớp học có $40$ học sinh, trong đó có $22$ bạn chơi bóng đá, $18$ bạn chơi cầu lông và $5$ bạn không chơi môn nào trong hai môn trên. Hỏi có bao nhiêu bạn chơi cả bóng đá lẫn cầu lông?

<details markdown="1">
<summary>Đáp án</summary>

Số bạn chơi ít nhất một trong hai môn là $n(B \cup C) = 40 - 5 = 35$ bạn.
Áp dụng công thức $n(B \cup C) = n(B) + n(C) - n(B \cap C)$:
$$35 = 22 + 18 - n(B \cap C) \implies n(B \cap C) = 40 - 35 = 5\text{ bạn}.$$
Vậy có $5$ bạn chơi cả hai môn.

</details>

**Câu 6.** Cho tập $A$ có $n$ phần tử ($n \in \mathbb{N}$). Hãy giải thích vì sao số tập con của $A$ bằng $2^n$ (gợi ý: xét xem mỗi phần tử có mấy lựa chọn khi lập một tập con). Kiểm chứng với $n = 0, 1, 2, 3$.

<details markdown="1">
<summary>Đáp án</summary>

Để tạo thành một tập con của $A$, với mỗi phần tử trong $n$ phần tử của $A$, ta có đúng **$2$ lựa chọn**: hoặc đưa phần tử đó vào tập con, hoặc không đưa vào. Theo quy tắc nhân, tổng số cách chọn (tức tổng số tập con) là $\underbrace{2 \times 2 \times \dots \times 2}_{n\text{ thừa số}} = 2^n$.
Kiểm chứng: $n = 0$ có $2^0 = 1$ tập con ($\varnothing$); $n = 1$ có $2^1 = 2$; $n = 2$ có $2^2 = 4$; $n = 3$ có $2^3 = 8$ tập con.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Nam viết: *"Tập hợp $X = \{x \in \mathbb{R} \mid x^2 + 1 = 0\}$ bằng tập hợp $Y = \{\varnothing\}$ vì cả hai đều rỗng."* Nhận xét của bạn Nam đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Bạn Nam nói **sai**. Phương trình $x^2 + 1 = 0$ vô nghiệm trên $\mathbb{R}$ nên $X = \varnothing$ (tập hợp không có phần tử nào, $n(X) = 0$). Trong khi đó, $Y = \{\varnothing\}$ là tập hợp chứa **một phần tử** (phần tử đó là $\varnothing$), nên $n(Y) = 1 \neq 0$. Do đó $X \neq Y$.

</details>

**Câu 8.** So sánh hai biểu thức $(A \setminus B) \cup (B \setminus A)$ và $(A \cup B) \setminus (A \cap B)$ bằng biểu đồ Venn. Chúng có luôn bằng nhau với mọi tập hợp $A, B$ không?

<details markdown="1">
<summary>Đáp án</summary>

**Có, chúng luôn bằng nhau!** Trên biểu đồ Venn, cả hai biểu thức đều biểu diễn phần tử thuộc đúng một trong hai tập $A$ hoặc $B$ (bỏ đi phần giao $A \cap B$ ở giữa). Tập hợp này trong toán học gọi là *hiệu đối xứng* của $A$ và $B$, kí hiệu $A \triangle B$.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Hãy thử mở rộng nguyên lí bù trừ cho **$3$ tập hợp** $A, B, C$: công thức tính $n(A \cup B \cup C)$ theo $n(A), n(B), n(C)$ và các phần giao đôi, giao ba sẽ như thế nào? (Gợi ý: vẽ $3$ vòng tròn cắt nhau và đếm xem phần giao ba $A \cap B \cap C$ bị cộng, trừ bao nhiêu lần!).

**Câu 10.** Dùng biểu đồ Venn để kiểm chứng **luật De Morgan** cho tập hợp: trong tập vũ trụ $E$, chứng minh rằng $C_E(A \cup B) = C_E A \cap C_E B$ và $C_E(A \cap B) = C_E A \cup C_E B$. Em thấy quy tắc này giống với quy tắc nào ở bài *Mệnh đề toán học*?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $A = \{1; 2; 3; 5\}$ và $B = \{2; 3; 4; 6\}$. Tìm $A \cap B$ và $A \cup B$.

<details>
<summary>Đáp án</summary>

$A \cap B = \{2; 3\}$; $\;A \cup B = \{1; 2; 3; 4; 5; 6\}$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm $C_{\mathbb{R}} A$ biết $A = (-\infty; 3]$.

<details>
<summary>Đáp án</summary>

Phần bù của $(-\infty; 3]$ trong $\mathbb{R}$ là $\mathbb{R} \setminus (-\infty; 3] = (3; +\infty)$.

</details>

**Bài tập 3 (Vận dụng).** Lớp 10A có $45$ học sinh, trong đó có $25$ bạn thích Toán, $20$ bạn thích Vật lí và $10$ bạn thích cả hai môn. Hỏi có bao nhiêu bạn không thích môn nào trong hai môn này?

<details>
<summary>Đáp án</summary>

Số bạn thích ít nhất một trong hai môn Toán hoặc Vật lí:
$n(T \cup L) = n(T) + n(L) - n(T \cap L) = 25 + 20 - 10 = 35$ bạn.
Số bạn không thích môn nào: $45 - 35 = 10$ bạn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giao ($A \cap B$):** lấy phần chung ("và"); **Hợp ($A \cup B$):** lấy gộp ("hoặc"); **Hiệu ($A \setminus B$):** lấy trong $A$ bỏ $B$; **Phần bù ($C_E A$):** $E \setminus A$ khi $A \subset E$.
- **Tập con của $\mathbb{R}$:** Luôn vẽ trục số và chú ý giữ hay bỏ đầu mút (`[` hay `(`) khi lấy hiệu hoặc phần bù.
- **Công thức đếm:** $n(A \cup B) = n(A) + n(B) - n(A \cap B)$.
</div>
