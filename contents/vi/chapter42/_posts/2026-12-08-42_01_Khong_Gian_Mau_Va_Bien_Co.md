---
layout: post
title: "Không gian mẫu và biến cố"
chapter: '42'
order: 1
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Mô tả không gian mẫu Omega, biến cố là tập con của Omega, biến cố đối, biến cố chắc chắn và biến cố không thể."
---

Ở lớp 9 ta đã làm quen với không gian mẫu $\Omega$ qua các phép thử nhỏ có thể liệt kê hết bằng tay. Nhưng nếu rút $5$ lá bài từ bộ $52$ lá, số kết quả lên tới $C_{52}^5 = 2\,598\,960$! Bằng ngôn ngữ tập hợp và tổ hợp, ta mô tả gọn gàng cả không gian mẫu khổng lồ đó lẫn **biến cố đối** của bất kì biến cố nào.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định không gian mẫu $\Omega$ và tính số phần tử $n(\Omega)$ bằng quy tắc cộng, quy tắc nhân, hoán vị $P_n$, chỉnh hợp $A_n^k$ và tổ hợp $C_n^k$;
- mô tả biến cố $A \subset \Omega$, nhận biết biến cố chắc chắn ($\Omega$), biến cố không thể ($\varnothing$) và **biến cố đối $\overline{A} = \Omega \setminus A$**;
- vận dụng linh hoạt công thức phần bù $n(A) = n(\Omega) - n(\overline{A})$ để giải nhanh các bài toán đếm dạng *"ít nhất một..."*.

</div>

## Bài toán mở đầu

Một hộp đựng $6$ viên bi xanh và $4$ viên bi đỏ cùng kích thước. Để phục vụ một trò chơi gây quỹ của lớp 10A, ban tổ chức cho người chơi lấy ngẫu nhiên đồng thời $3$ viên bi. Người chơi thắng cuộc nếu xảy ra biến cố $A$: *"Lấy được ít nhất $1$ viên bi đỏ"*.

Một bạn bắt đầu liệt kê trực tiếp các trường hợp thuận lợi: lấy được đúng $1$ bi đỏ (và $2$ bi xanh), đúng $2$ bi đỏ (và $1$ bi xanh), hoặc cả $3$ bi đều đỏ — rồi tính riêng từng trường hợp và cộng lại. Bạn khác chỉ liếc qua đề bài và nói: *"Tớ chỉ cần tính đúng một trường hợp rồi lấy tổng số trừ đi là xong!"*

**Câu hỏi:** Tại sao bạn thứ hai có thể tính số kết quả thuận lợi của biến cố *"ít nhất $1$ bi đỏ"* chỉ qua một phép tính duy nhất, và trường hợp nào chính là "phần bù" mà bạn ấy đã nhìn ra?

## Trực giác và Khám phá

Để hiểu mẹo của bạn thứ hai, hãy hình dung toàn bộ không gian mẫu $\Omega$ giống như một **chiếc bánh tròn** gồm $n(\Omega)$ miếng nhỏ bằng nhau. Mỗi biến cố $A$ là một phần của chiếc bánh đó, còn phần còn lại nằm ngoài $A$ chính là **biến cố đối $\overline{A}$** ("$A$ không xảy ra").

Hai phần $A$ và $\overline{A}$ không bao giờ chồng lấn lên nhau và ghép lại vừa khít cả chiếc bánh $\Omega$:
$$n(A) + n(\overline{A}) = n(\Omega).$$

Bây giờ hãy nhìn vào câu *"Lấy được ít nhất $1$ bi đỏ"* khi bốc $3$ viên:
- Nếu đếm trực tiếp $A$, ta phải chia thành $3$ mảnh rời nhau: ($1$ đỏ, $2$ xanh), ($2$ đỏ, $1$ xanh), ($3$ đỏ).
- Nếu nhìn sang phần còn lại $\overline{A}$ (*"Không có bi đỏ nào"*), toàn bộ $3$ viên lấy ra bắt buộc phải là **màu xanh** — chỉ có **duy nhất $1$ mảnh**!

Khi kích thước mẫu $n(\Omega)$ lên đến hàng nghìn hoặc hàng triệu, việc nhận diện đúng công cụ tổ hợp ($P_n, A_n^k$ hay $C_n^k$) để đếm $n(\Omega)$ và chuyển sang đếm phần bù $\overline{A}$ giúp rút ngắn lời giải gấp nhiều lần và giảm hẳn nguy cơ đếm sót trường hợp.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Không gian mẫu và biến cố).**
- **Không gian mẫu $\Omega$** là tập hợp tất cả các kết quả có thể xảy ra của một phép thử ngẫu nhiên. Số phần tử của không gian mẫu kí hiệu là $n(\Omega)$.
- Mỗi **biến cố** $A$ liên quan đến phép thử được mô tả bằng một **tập con** của không gian mẫu ($A \subset \Omega$). Kết quả của phép thử thuộc $A$ gọi là **kết quả thuận lợi** cho $A$.
- Tập rỗng $\varnothing$ gọi là **biến cố không thể** (không bao giờ xảy ra); tập $\Omega$ gọi là **biến cố chắc chắn** (luôn xảy ra).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Biến cố đối).** Cho biến cố $A \subset \Omega$. Tập hợp tất cả các kết quả của $\Omega$ **không** thuộc $A$ được gọi là **biến cố đối** của $A$, kí hiệu là $\overline{A}$ (đọc là "$A$ không xảy ra").

$$\overline{A} = \Omega \setminus A, \qquad n(\overline{A}) = n(\Omega) - n(A).$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo giải toán "Ít nhất một".** Khi biến cố $A$ có dạng *"Chọn được ít nhất $1$ phần tử loại X"* (phải xét nhiều trường hợp: $1$, $2$, $3\ldots$), hãy chuyển ngay sang xét biến cố đối $\overline{A}$: *"Không có phần tử loại X nào"* — thường chỉ có đúng $1$ trường hợp! Khi biến cố $A$ là *"ít nhất $2$ phần tử loại X"*, biến cố đối $\overline{A}$ là *"có $0$ hoặc $1$ phần tử loại X"*.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm chỉnh hợp $A_n^k$ với tổ hợp $C_n^k$ khi đếm $n(\Omega)$:**
   - Nếu **lấy đồng thời** hoặc **không phân biệt thứ tự** (ví dụ: chọn $3$ học sinh đi trực nhật, bốc đồng thời $3$ bi), dùng **tổ hợp $C_n^k$**.
   - Nếu **xếp thứ tự** hoặc **phân công chức vụ khác nhau** (ví dụ: chọn $1$ lớp trưởng, $1$ lớp phó, $1$ thủ quỹ; hoặc lập số tự nhiên có các chữ số khác nhau), dùng **chỉnh hợp $A_n^k$**.
2. **Xác định sai biến cố đối:** Biến cố đối của *"Cả $3$ viên bi đều màu xanh"* **không** phải là *"Cả $3$ viên bi đều màu đỏ"*, mà là *"Có ít nhất $1$ viên bi không phải màu xanh"* (tức có $1$, $2$ hoặc $3$ bi khác màu xanh).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải quyết Bài toán mở đầu).** Một hộp có $6$ bi xanh và $4$ bi đỏ. Lấy ngẫu nhiên đồng thời $3$ viên bi. Tính $n(\Omega)$ và số kết quả thuận lợi cho biến cố $A$: *"Lấy được ít nhất $1$ bi đỏ"*.

- Tổng số bi là $6 + 4 = 10$ viên. Vì lấy đồng thời $3$ viên nên:
  $$n(\Omega) = C_{10}^3 = \dfrac{10 \cdot 9 \cdot 8}{3!} = 120.$$
- Xét biến cố đối $\overline{A}$: *"Cả $3$ viên lấy ra đều màu xanh"* (không có bi đỏ nào).
  Số cách chọn $3$ viên từ $6$ viên bi xanh là:
  $$n(\overline{A}) = C_6^3 = \dfrac{6 \cdot 5 \cdot 4}{3!} = 20.$$
- Suy ra số kết quả thuận lợi cho $A$ là:
  $$n(A) = n(\Omega) - n(\overline{A}) = 120 - 20 = 100.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chọn ban cán sự bằng tổ hợp và phần bù).** Một tổ gồm $7$ bạn nam và $5$ bạn nữ. Giáo viên chọn ngẫu nhiên $5$ bạn lập thành một đội tình nguyện. Tính $n(\Omega)$ và số kết quả thuận lợi cho biến cố $B$: *"Trong đội được chọn có ít nhất $1$ bạn nữ"*.

- Tổng số học sinh trong tổ là $7 + 5 = 12$. Số cách chọn $5$ bạn từ $12$ bạn là:
  $$n(\Omega) = C_{12}^5 = \dfrac{12 \cdot 11 \cdot 10 \cdot 9 \cdot 8}{5!} = 792.$$
- Biến cố đối $\overline{B}$: *"Đội được chọn không có bạn nữ nào"* (tức cả $5$ bạn đều là nam):
  $$n(\overline{B}) = C_7^5 = \dfrac{7 \cdot 6}{2!} = 21.$$
- Số kết quả thuận lợi cho biến cố $B$ là:
  $$n(B) = n(\Omega) - n(\overline{B}) = 792 - 21 = 771.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dùng quy tắc nhân và chỉnh hợp cho mật khẩu có thứ tự).** Một khóa số gồm $4$ chữ số được chọn ngẫu nhiên từ tập $\{0; 1; 2; \ldots; 9\}$ (chữ số đầu tiên được phép là $0$). Tính $n(\Omega)$ và số kết quả thuận lợi cho biến cố $C$: *"Mã khóa có ít nhất hai chữ số giống nhau"*.

- Vì mỗi vị trí trong $4$ vị trí đều có $10$ cách chọn độc lập nên theo quy tắc nhân:
  $$n(\Omega) = 10^4 = 10\,000.$$
- Biến cố đối $\overline{C}$: *"Cả $4$ chữ số trong mã khóa đôi một khác nhau"*.
  Số cách chọn $4$ chữ số khác nhau có thứ tự từ $10$ chữ số là chỉnh hợp chập $4$ của $10$:
  $$n(\overline{C}) = A_{10}^4 = 10 \cdot 9 \cdot 8 \cdot 7 = 5\,040.$$
- Số kết quả thuận lợi cho biến cố $C$ là:
  $$n(C) = 10\,000 - 5\,040 = 4\,960.$$
</div>

## Ứng dụng

Việc mô tả không gian mẫu bằng tổ hợp và biến cố đối được dùng thường xuyên trong các hệ thống hiện đại:
- **An toàn thông tin và mật khẩu:** Đánh giá độ mạnh của mã PIN $4\text{–}6$ chữ số hay mật khẩu gồm chữ hoa, chữ thường, kí tự đặc biệt dựa trên $n(\Omega)$ và số lượng mã yếu (như mã toàn số giống nhau hay thiếu chữ số).
- **Kiểm soát chất lượng công nghiệp:** Khi lấy mẫu kiểm tra $k$ sản phẩm từ một lô hàng lớn, biến cố *"Phát hiện ít nhất $1$ phế phẩm trong mẫu"* được đếm trực tiếp thông qua biến cố đối *"Cả $k$ sản phẩm kiểm tra đều đạt chuẩn"*.
- **Lập lịch và phân bổ nguồn lực:** Tính số cách ghép đội dự án thỏa mãn ràng buộc tối thiểu (có ít nhất một lập trình viên, ít nhất một kĩ sư kiểm thử).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa không gian mẫu và biến cố đối]({{ site.baseurl }}/public/images/chapter42/ex_42_01_sample_space.svg)

**Bài 1.** Từ một hộp gồm $5$ tấm thẻ đánh số từ $1$ đến $5$, rút ngẫu nhiên lần lượt $2$ thẻ (không hoàn lại) để lập thành một số có $2$ chữ số. Tính $n(\Omega)$ và mô tả biến cố $A$: *"Số lập được chia hết cho $5$"*.

<details markdown="1">
<summary>Đáp án</summary>

Số kết quả của không gian mẫu là $n(\Omega) = A_5^2 = 5 \cdot 4 = 20$.
Số có $2$ chữ số khác nhau từ $\{1; 2; 3; 4; 5\}$ chia hết cho $5$ khi tận cùng là $5$:
$$A = \{15; 25; 35; 45\} \implies n(A) = 4.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Gieo một con xúc xắc cân đối $2$ lần. Xét biến cố $M$: *"Cả hai lần đều xuất hiện mặt có số chấm chẵn"*. Hãy phát biểu bằng lời biến cố đối $\overline{M}$ và tính $n(\overline{M})$.

<details markdown="1">
<summary>Đáp án</summary>

- Không gian mẫu có $n(\Omega) = 6 \cdot 6 = 36$.
- Biến cố đối $\overline{M}$: *"Có ít nhất một lần xuất hiện mặt có số chấm lẻ"*.
- Số kết quả cả hai lần đều chẵn là $n(M) = 3 \cdot 3 = 9$, suy ra $n(\overline{M}) = 36 - 9 = 27$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Một đoàn đại biểu gồm $6$ người được chọn ngẫu nhiên từ $5$ giáo viên và $7$ học sinh. Tính số phần tử của không gian mẫu $n(\Omega)$ và số kết quả thuận lợi cho biến cố $K$: *"Trong đoàn có ít nhất $2$ giáo viên"*.

<details markdown="1">
<summary>Đáp án</summary>

- Tổng cộng có $5 + 7 = 12$ người, nên $n(\Omega) = C_{12}^6 = 924$.
- Biến cố đối $\overline{K}$: *"Trong đoàn có không quá $1$ giáo viên"* (tức $0$ giáo viên hoặc $1$ giáo viên):
  - Trường hợp $0$ giáo viên (cả $6$ đều là học sinh): $C_7^6 = 7$ cách.
  - Trường hợp $1$ giáo viên và $5$ học sinh: $C_5^1 \cdot C_7^5 = 5 \cdot 21 = 105$ cách.
  Suy ra $n(\overline{K}) = 7 + 105 = 112$.
- Vậy $n(K) = n(\Omega) - n(\overline{K}) = 924 - 112 = 812$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Để đếm số cách chọn $3$ học sinh từ $6$ bạn nam và $4$ bạn nữ sao cho *"có ít nhất $1$ bạn nữ"*, bạn An làm như sau:
*"Chọn trước $1$ bạn nữ trong $4$ bạn nữ (có $4$ cách), rồi chọn $2$ bạn tùy ý trong $9$ bạn còn lại (có $C_9^2 = 36$ cách). Vậy có $4 \cdot 36 = 144$ cách."*
Trong khi đó, dùng phần bù cho kết quả $C_{10}^3 - C_6^3 = 120 - 20 = 100$ cách. Vì sao kết quả của An lại lớn hơn đáp án đúng tới $44$ cách?

<details markdown="1">
<summary>Đáp án</summary>

Cách làm của An bị **đếm lặp (đếm trùng)** những nhóm có từ $2$ bạn nữ trở lên!
Chẳng hạn, với nhóm gồm $2$ bạn nữ ($N_1, N_2$) và $1$ bạn nam ($M_1$):
- Lần 1: An chọn $N_1$ trước, rồi chọn $\{N_2, M_1\}$ trong $9$ bạn còn lại.
- Lần 2: An chọn $N_2$ trước, rồi chọn $\{N_1, M_1\}$ trong $9$ bạn còn lại.
Cả hai lần đều tạo ra cùng một nhóm $\{N_1, N_2, M_1\}$ nhưng bị An tính thành $2$ lần (nhóm $3$ bạn nữ còn bị tính lặp thành $3$ lần). Dùng biến cố đối $C_{10}^3 - C_6^3$ mới bảo đảm không bao giờ đếm trùng.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Trong một giải đấu có $n$ đội bóng thi đấu vòng tròn một lượt (mỗi cặp đội gặp nhau đúng $1$ lần). Tổng số trận đấu là $n(\Omega) = C_n^2$. Nếu ban tổ chức muốn chọn ngẫu nhiên $2$ trận đấu để phát sóng trực tiếp vào khung giờ vàng, làm thế nào dùng biến cố đối để đếm số cặp trận đấu **có chung ít nhất một đội bóng**?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Gieo một đồng xu $3$ lần liên tiếp. Tính $n(\Omega)$ và viết tập hợp biến cố đối của $E$: *"Có ít nhất một lần mặt Ngửa"*.

<details>
<summary>Đáp án</summary>

$n(\Omega) = 2^3 = 8$. Biến cố đối $\overline{E}$ là *"Cả $3$ lần đều ra mặt Sấp"*: $\overline{E} = \{\text{SSS}\}$.

</details>

**Bài tập 2 (Thông hiểu).** Chọn ngẫu nhiên $4$ bạn từ một tổ gồm $10$ bạn. Tính số phần tử không gian mẫu $n(\Omega)$.

<details>
<summary>Đáp án</summary>

$n(\Omega) = C_{10}^4 = \dfrac{10 \cdot 9 \cdot 8 \cdot 7}{24} = 210$.

</details>

**Bài tập 3 (Vận dụng).** Một đề thi trắc nghiệm có $5$ câu hỏi, mỗi câu có $4$ phương án (A, B, C, D). Một bạn chọn ngẫu nhiên đáp án cho cả $5$ câu. Tính số phần tử không gian mẫu và số kết quả thuận lợi cho biến cố *"Không đúng câu nào cả"*.

<details>
<summary>Đáp án</summary>

Mỗi câu có $4$ cách chọn $\implies n(\Omega) = 4^5 = 1\,024$.
Để không đúng câu nào, mỗi câu có $3$ phương án sai $\implies n(A) = 3^5 = 243$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Không gian mẫu $\Omega$:** Tập hợp mọi kết quả có thể, thường đếm $n(\Omega)$ bằng quy tắc nhân, hoán vị $P_n$, chỉnh hợp $A_n^k$ hoặc tổ hợp $C_n^k$.
- **Biến cố đối $\overline{A} = \Omega \setminus A$:** Thỏa mãn $n(A) + n(\overline{A}) = n(\Omega)$.
- **Chiến lược *"ít nhất một"*:** Luôn kiểm tra xem đếm $\overline{A}$ rồi lấy $n(\Omega) - n(\overline{A})$ có gọn và tránh đếm trùng hơn không.
</div>
