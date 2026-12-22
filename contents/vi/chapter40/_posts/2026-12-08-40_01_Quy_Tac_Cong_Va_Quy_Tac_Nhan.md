---
layout: post
title: "Quy tắc cộng và quy tắc nhân"
chapter: '40'
order: 1
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Phân biệt quy tắc cộng (các phương án loại trừ nhau) và quy tắc nhân (các công đoạn nối tiếp nhau) cùng sơ đồ hình cây."
---

Một thực đơn có $3$ món phở và $4$ món bún: nếu chỉ chọn **một** món để ăn sáng, bạn có $3 + 4 = 7$ lựa chọn (**quy tắc cộng**). Nhưng nếu chọn **một** món ăn sáng và **một** loại nước uống trong $2$ loại trà đá hoặc cà phê, bạn ghép được $7 \cdot 2 = 14$ cặp bữa sáng (**quy tắc nhân**). Phân biệt rạch ròi giữa các phương án rời nhau và các công đoạn nối tiếp nhau là nền tảng của mọi bài toán đếm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và áp dụng chính xác **quy tắc cộng** và **quy tắc nhân** trong các bài toán đếm;
- sử dụng **sơ đồ hình cây** để trực quan hoá các bước chọn và kiểm tra lại kết quả;
- phối hợp linh hoạt cả hai quy tắc trong bài toán lập số, chọn đường đi và đếm ước số.

</div>

## Bài toán mở đầu

Để bảo vệ tài khoản học tập, nhà trường yêu cầu mỗi học sinh tạo một mã số PIN gồm $3$ chữ số đôi một khác nhau được lấy từ tập $\{0; 1; 2; 3; 4; 5\}$, sao cho mã PIN đó phải là một số **chia hết cho $5$**.

Một học sinh nhẩm tính: *"Chữ số cuối phải là $0$ hoặc $5$ nên có $2$ cách chọn. Sau khi chọn chữ số cuối thì còn $5$ chữ số cho hàng trăm và $4$ chữ số cho hàng chục, vậy có $2 \cdot 5 \cdot 4 = 40$ mã PIN."* Nhưng khi viết ra giấy để kiểm tra, bạn ấy lại thấy có vài mã bắt đầu bằng chữ số $0$ (chỉ còn là số có $2$ chữ số nếu hiểu là số tự nhiên!), hoặc nếu bỏ $0$ ở đầu thì số cách chọn hàng trăm ở hai trường hợp tận cùng $0$ và tận cùng $5$ lại không giống nhau.

**Câu hỏi:** Khi lập một số tự nhiên có $3$ chữ số đôi một khác nhau từ $\{0; 1; 2; 3; 4; 5\}$ và chia hết cho $5$, vì sao không thể nhân gộp một mạch mà phải tách trường hợp, và kết quả đúng là bao nhiêu số?

## Trực giác và Khám phá

Mọi bài toán đếm đều xoay quanh hai chữ: **"hoặc"** và **"và"**.

- **Khi bạn đứng trước nhiều phương án thay thế lẫn nhau ("hoặc"):** Chọn phương án $A$ là công việc coi như xong, không làm thêm phương án $B$ nữa. Khi đó số cách tổng cộng là **tổng** số cách của từng phương án (**quy tắc cộng**).
- **Khi bạn phải đi qua nhiều công đoạn nối tiếp nhau ("và"):** Xong bước $1$ chưa đủ, phải làm tiếp bước $2$, bước $3$ mới hoàn thành công việc. Nếu ta vẽ một **sơ đồ hình cây**, mỗi lựa chọn ở bước $1$ mọc ra $n$ nhánh ở bước $2$, rồi mỗi nhánh lại chẻ tiếp ở bước $3$. Đếm tổng số lá ở cuối cây chính là **tích** số nhánh qua từng tầng (**quy tắc nhân**).

Trong bài toán mở đầu, sở dĩ ta phải **chia trường hợp** (dùng quy tắc cộng ở ngoài) trước khi **nhân các bước chọn** (dùng quy tắc nhân ở trong mỗi trường hợp) là vì chữ số hàng trăm không được bằng $0$. Nếu hàng đơn vị đã lấy $0$ thì hàng trăm còn tới $5$ lựa chọn; ngược lại nếu hàng đơn vị lấy $5$ thì hàng trăm chỉ còn $4$ lựa chọn (vì phải né cả $5$ lẫn $0$). Tách đúng trường hợp giúp số nhánh ở mỗi tầng của sơ đồ hình cây luôn cố định!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Quy tắc cộng).** Giả sử một công việc có thể được thực hiện theo một trong hai phương án khác nhau:

- Phương án thứ nhất có $m$ cách thực hiện;
- Phương án thứ hai có $n$ cách thực hiện (không trùng với bất kì cách nào của phương án thứ nhất).

Khi đó, số cách thực hiện công việc đó là **$m + n$** cách.

*(Quy tắc cộng mở rộng tự nhiên cho nhiều phương án đôi một rời nhau: $m_1 + m_2 + \dots + m_k$.)*
</div>

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Quy tắc nhân).** Giả sử một công việc nào đó bao gồm hai công đoạn liên tiếp $A$ và $B$:

- Công đoạn $A$ có thể làm theo $m$ cách;
- Với mỗi cách thực hiện công đoạn $A$, công đoạn $B$ có $n$ cách thực hiện.

Khi đó, số cách thực hiện công việc đó là **$m \cdot n$** cách.

*(Quy tắc nhân mở rộng tự nhiên cho công việc gồm $k$ công đoạn nối tiếp nhau: $m_1 \cdot m_2 \cdot \ldots \cdot m_k$.)*
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm "cộng" thành "nhân" (hoặc ngược lại):** Chọn $1$ học sinh từ $18$ nam và $22$ nữ là chọn $1$ người (xong việc ngay $\to$ cộng: $18 + 22 = 40$); còn chọn $1$ cặp song ca gồm $1$ nam **và** $1$ nữ là $2$ công đoạn liên tiếp ($\to$ nhân: $18 \cdot 22 = 396$).
- **Quên chọn vị trí có điều kiện trước:** Với bài toán lập số tự nhiên, luôn ưu tiên chọn **chữ số có điều kiện ràng buộc** trước (như chữ số tận cùng khi cần số chẵn/lẻ/chia hết cho $5$, và chữ số đứng đầu phải khác $0$).
- **Đếm trùng hoặc sót khi hai trường hợp không rời nhau:** Chỉ được cộng trực tiếp khi các phương án hoàn toàn tách biệt (không có cách nào vừa thuộc phương án $1$ vừa thuộc phương án $2$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lập số chẵn có điều kiện khác nhau).** Từ các chữ số $\{1; 2; 3; 4; 5\}$, lập được bao nhiêu số tự nhiên có $3$ chữ số đôi một khác nhau và là số chẵn?

*Lời giải.*

Gọi số cần lập có dạng $\overline{abc}$ với $a, b, c \in \{1; 2; 3; 4; 5\}$ đôi một khác nhau.

- **Bước 1:** Chọn $c$ (ưu tiên điều kiện số chẵn): $c \in \{2; 4\}$ nên có **$2$ cách**.
- **Bước 2:** Chọn $a$ (khác $c$): còn **$4$ cách**.
- **Bước 3:** Chọn $b$ (khác $c$ và $a$): còn **$3$ cách**.

Theo quy tắc nhân, lập được $2 \cdot 4 \cdot 3 = 24$ số.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải bài toán mở đầu — phối hợp quy tắc cộng và nhân).** Từ các chữ số $\{0; 1; 2; 3; 4; 5\}$, lập được bao nhiêu số tự nhiên có $3$ chữ số đôi một khác nhau và chia hết cho $5$?

*Lời giải.*

Số cần lập có dạng $\overline{abc}$ ($a \neq 0$, $a, b, c$ đôi một khác nhau) và chia hết cho $5$, nên $c \in \{0; 5\}$. Ta chia thành hai trường hợp rời nhau:

- **Trường hợp 1 ($c = 0$):**
  - Chọn $c = 0$: có $1$ cách.
  - Chọn $a \neq 0$: còn $5$ chữ số $\{1; 2; 3; 4; 5\}$, nên có $5$ cách.
  - Chọn $b$ (khác $0$ và $a$): còn $4$ cách.
  - Số các số ở trường hợp 1 là: $1 \cdot 5 \cdot 4 = 20$ số.

- **Trường hợp 2 ($c = 5$):**
  - Chọn $c = 5$: có $1$ cách.
  - Chọn $a$ (khác $0$ và $5$): còn $4$ chữ số $\{1; 2; 3; 4\}$, nên có $4$ cách.
  - Chọn $b$ (khác $5$ và $a$, có thể lấy $0$): còn $4$ cách.
  - Số các số ở trường hợp 2 là: $1 \cdot 4 \cdot 4 = 16$ số.

Theo quy tắc cộng, tổng cộng có $20 + 16 = 36$ số thoả mãn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đếm đường đi qua mạng lưới).** Từ thành phố $A$ đến thành phố $B$ có $4$ con đường, từ $B$ đến $C$ có $3$ con đường. Ngoài ra còn có $2$ con đường đi thẳng từ $A$ đến $C$ mà không qua $B$. Hỏi có bao nhiêu cách đi từ $A$ đến $C$?

*Lời giải.*

Có hai phương án di chuyển từ $A$ đến $C$ loại trừ nhau:
- **Phương án 1 (Đi qua $B$):** Gồm $2$ công đoạn $A \to B$ ($4$ cách) và $B \to C$ ($3$ cách), nên có $4 \cdot 3 = 12$ cách.
- **Phương án 2 (Đi thẳng $A \to C$):** Có $2$ cách.

Theo quy tắc cộng, tổng số cách đi từ $A$ đến $C$ là $12 + 2 = 14$ cách.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đếm số ước nguyên dương của một số).** Số $360$ có bao nhiêu ước nguyên dương?

*Lời giải.*

Phân tích $360$ ra thừa số nguyên tố:

$$360 = 2^3 \cdot 3^2 \cdot 5^1.$$

Mỗi ước nguyên dương $d$ của $360$ đều có dạng $d = 2^a \cdot 3^b \cdot 5^c$, trong đó:
- $a \in \{0; 1; 2; 3\}$: có $4$ cách chọn số mũ cho thừa số $2$;
- $b \in \{0; 1; 2\}$: có $3$ cách chọn số mũ cho thừa số $3$;
- $c \in \{0; 1\}$: có $2$ cách chọn số mũ cho thừa số $5$.

Theo quy tắc nhân, số $360$ có tất cả $4 \cdot 3 \cdot 2 = 24$ ước nguyên dương.
</div>

## Ứng dụng

- **Tính không gian mật khẩu và bảo mật số:** Khi biết độ dài mật khẩu và tập kí tự hợp lệ (chữ hoa, chữ thường, chữ số, kí tự đặc biệt), quy tắc nhân cho biết ngay tổng số tổ hợp có thể thử, giúp đánh giá độ an toàn trước tấn công dò mật khẩu.
- **Quy hoạch biển số xe, mã bưu chính và số điện thoại:** Nhà quản lí dùng quy tắc nhân để tính xem một định dạng mã (ví dụ $2$ chữ cái + $5$ chữ số) đủ cấp cho tối đa bao nhiêu phương tiện hoặc thuê bao.
- **Phân tích thuật toán và cấu hình phần cứng:** Trong tin học, quy tắc cộng và quy tắc nhân giúp ước lượng số nhánh rẽ của cây quyết định hoặc số trạng thái khả dĩ của một hệ thống gồm nhiều công tắc độc lập.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc cộng và quy tắc nhân]({{ site.baseurl }}/public/images/chapter40/ex_40_01_add_mul_rule.svg)

1. Trong tủ đồ có $5$ chiếc áo sơ mi và $3$ chiếc áo phông (các áo đều khác nhau). Có bao nhiêu cách chọn $1$ chiếc áo để mặc? Nếu có thêm $4$ chiếc quần tây khác nhau, có bao nhiêu cách chọn một bộ gồm $1$ áo và $1$ quần?

<details markdown="1">
<summary>Đáp án</summary>

- Chọn $1$ chiếc áo (sơ mi hoặc phông, quy tắc cộng): $5 + 3 = 8$ cách.
- Chọn $1$ bộ gồm $1$ áo và $1$ quần (quy tắc nhân): $8 \cdot 4 = 32$ bộ.

</details>

2. Từ các chữ số $\{1; 2; 3; 4; 5; 6\}$, lập được bao nhiêu số tự nhiên có $3$ chữ số (không nhất thiết khác nhau) và là số lẻ?

<details markdown="1">
<summary>Đáp án</summary>

- Hàng đơn vị (lẻ $\in \{1; 3; 5\}$): $3$ cách.
- Hàng trăm và hàng chục (tuỳ ý trong $6$ chữ số): mỗi vị trí $6$ cách.
Theo quy tắc nhân: $3 \cdot 6 \cdot 6 = 108$ số.

</details>

### Bậc 2: Hiểu khái niệm

1. Một bạn có $4$ bút xanh và $3$ bút đỏ. Khi được hỏi: *"Có bao nhiêu cách chọn $2$ chiếc bút khác màu?"*, bạn ấy trả lời $4 + 3 = 7$ cách. Bạn ấy đúng hay sai? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

**Sai.** Để có $2$ chiếc bút khác màu, bạn phải thực hiện liên tiếp hai công đoạn: chọn $1$ bút xanh ($4$ cách) **và** chọn $1$ bút đỏ ($3$ cách). Theo quy tắc nhân, số cách đúng là $4 \cdot 3 = 12$ cách (còn $4 + 3 = 7$ là số cách chọn $1$ chiếc bút duy nhất).

</details>

2. Giải thích vì sao khi đếm các số tự nhiên có $3$ chữ số đôi một khác nhau từ $\{0; 1; 2; 3; 4; 5\}$ chia hết cho $5$, ta không thể chọn hàng đơn vị $2$ cách ($0$ hoặc $5$) rồi nhân thẳng với $4$ cách cho hàng trăm?

<details markdown="1">
<summary>Đáp án</summary>

Vì số cách chọn chữ số hàng trăm phụ thuộc vào việc hàng đơn vị đã lấy $0$ hay $5$: nếu hàng đơn vị là $0$, hàng trăm có $5$ cách chọn; nếu hàng đơn vị là $5$, hàng trăm chỉ còn $4$ cách (do phải tránh cả $0$ lẫn $5$). Khi số nhánh của bước sau thay đổi theo lựa chọn bước trước, bắt buộc phải tách trường hợp!

</details>

### Bậc 3: Phân tích và Chứng minh

1. Từ các chữ số $\{0; 1; 2; 3; 4; 5; 6\}$, lập được bao nhiêu số tự nhiên có $4$ chữ số đôi một khác nhau và **lớn hơn $4\,000$**?

<details markdown="1">
<summary>Đáp án</summary>

Gọi số cần lập là $\overline{abcd}$ ($a, b, c, d$ đôi một khác nhau).
Để $\overline{abcd} > 4\,000$, chữ số hàng nghìn $a$ phải thuộc $\{4; 5; 6\}$ (vì nếu $a = 4$, các chữ số sau khác $4$ nên $b, c, d$ không thể cùng bằng $0$, chắc chắn $\overline{4bcd} > 4\,000$!).
- Chọn $a \in \{4; 5; 6\}$: $3$ cách.
- Chọn $b, c, d$ lần lượt từ $6$ chữ số còn lại: $6 \cdot 5 \cdot 4$ cách.
Tổng số cách: $3 \cdot 6 \cdot 5 \cdot 4 = 360$ số.

</details>

2. Một mật khẩu dài $4$ kí tự gồm $2$ chữ cái in hoa (trong $26$ chữ cái tiếng Anh) đứng đầu, theo sau là $2$ chữ số (từ $0$ đến $9$). Hỏi lập được bao nhiêu mật khẩu nếu:
a) các kí tự được phép lặp lại; $\qquad$ b) hai chữ cái khác nhau và hai chữ số khác nhau?

<details markdown="1">
<summary>Đáp án</summary>

a) Được phép lặp lại: $26 \cdot 26 \cdot 10 \cdot 10 = 67\,600$ mật khẩu.
b) Không lặp lại: $26 \cdot 25 \cdot 10 \cdot 9 = 58\,500$ mật khẩu.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai quy tắc đếm cơ bản trong bảng sau rồi trả lời câu hỏi: Khi gặp bài toán *"Từ $\{1; 2; 3; 4; 5\}$, lập được bao nhiêu số tự nhiên có $3$ chữ số đôi một khác nhau có chứa ít nhất một chữ số $5$?"*, vì sao dùng **phương pháp phần bù** (tổng số trừ đi số không chứa $5$) lại gọn và ít sai sót hơn chia trường hợp?

| Tiêu chí | Quy tắc cộng | Quy tắc nhân |
| :--- | :--- | :--- |
| Từ khoá nhận biết | "Hoặc", chia trường hợp | "Và", thực hiện nối tiếp các công đoạn |
| Điều kiện áp dụng | Các phương án phải rời nhau (không trùng) | Mỗi cách ở bước trước cho cùng số cách ở bước sau |
| Phép toán | $m_1 + m_2 + \dots + m_k$ | $m_1 \cdot m_2 \cdot \dots \cdot m_k$ |

<details markdown="1">
<summary>Đáp án</summary>

Nếu đếm trực tiếp số có $3$ chữ số khác nhau chứa chữ số $5$, ta phải chia $3$ trường hợp ($5$ đứng hàng trăm, hàng chục, hoặc hàng đơn vị). Với **phần bù**: tổng số có $3$ chữ số khác nhau là $5 \cdot 4 \cdot 3 = 60$ số; số không chứa chữ số $5$ (lập từ $\{1; 2; 3; 4\}$) là $4 \cdot 3 \cdot 2 = 24$ số. Suy ra có ngay $60 - 24 = 36$ số — chỉ $2$ phép nhân và $1$ phép trừ, tránh hoàn toàn nguy cơ đếm sót trường hợp!

</details>

### Bậc 5: Khám phá mở rộng

Trong Quy tắc cộng, ta luôn yêu cầu hai phương án $A$ và $B$ không có cách nào trùng nhau. Vậy nếu $A$ có $m$ cách, $B$ có $n$ cách, nhưng có đúng $k$ cách vừa thuộc $A$ vừa thuộc $B$ thì công thức $m + n$ cần điều chỉnh thế nào để không bị đếm hai lần? Hãy thử áp dụng ý tưởng này để đếm xem từ $1$ đến $100$ có bao nhiêu số nguyên chia hết cho $2$ hoặc chia hết cho $3$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một lớp có $18$ nam và $22$ nữ. Có bao nhiêu cách chọn $1$ bạn làm lớp trưởng? Có bao nhiêu cách chọn $1$ đôi song ca gồm $1$ nam và $1$ nữ?

<details>
<summary>Đáp án</summary>

- Chọn $1$ bạn (nam hoặc nữ, quy tắc cộng): $18 + 22 = 40$ cách.
- Chọn $1$ nam và $1$ nữ (quy tắc nhân): $18 \cdot 22 = 396$ cách.

</details>

**Bài tập 2 (Thông hiểu).** Từ thành phố A đến B có $3$ con đường, từ B đến C có $4$ con đường. Có bao nhiêu cách đi từ A đến C qua B rồi quay về A mà không đi lại con đường nào đã đi?

<details>
<summary>Đáp án</summary>

- Lượt đi A $\to$ B $\to$ C: $3 \cdot 4 = 12$ cách.
- Lượt về C $\to$ B $\to$ A (bỏ $2$ con đường đã đi): $3 \cdot 2 = 6$ cách.
Tổng số cách: $12 \cdot 6 = 72$ cách.

</details>

**Bài tập 3 (Vận dụng).** Có bao nhiêu số tự nhiên gồm $3$ chữ số đôi một khác nhau lập từ $\{0; 1; 2; 3; 4\}$?

<details>
<summary>Đáp án</summary>

- Chữ số hàng trăm khác $0$: có $4$ cách ($1, 2, 3$ hoặc $4$).
- Chữ số hàng chục (khác hàng trăm, có thể lấy $0$): còn $4$ cách.
- Chữ số hàng đơn vị: còn $3$ cách.
Tổng cộng: $4 \cdot 4 \cdot 3 = 48$ số.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy tắc cộng:** Chia các phương án rời nhau ("hoặc") $\implies$ cộng số cách.
- **Quy tắc nhân:** Chia các công đoạn liên tiếp ("và") $\implies$ nhân số cách.
- **Chiến lược giải bài:** Ưu tiên vị trí có điều kiện ràng buộc trước; tách trường hợp khi số nhánh ở bước sau phụ thuộc vào lựa chọn ở bước trước.
</div>
