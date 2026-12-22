---
layout: post
title: "Hoán vị, chỉnh hợp và tổ hợp"
chapter: '40'
order: 2
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Công thức tính hoán vị P_n, chỉnh hợp A_n^k, tổ hợp C_n^k và cách phân biệt có xếp thứ tự hay không."
---

Có $10$ học sinh ứng cử: nếu chọn $3$ bạn xếp vào $3$ chức vụ **Lớp trưởng, Lớp phó, Thủ quỹ** (có phân biệt thứ tự vai trò) thì số cách khác hẳn với việc chỉ chọn một **nhóm $3$ bạn** đi trực nhật (không phân biệt thứ tự). Ba công thức đếm kinh điển — **hoán vị, chỉnh hợp và tổ hợp** — giúp ta xử lí gọn gàng mọi bài toán chọn và sắp xếp như vậy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt chính xác ba khái niệm **hoán vị ($P_n$)**, **chỉnh hợp ($A_n^k$)** và **tổ hợp ($C_n^k$)**;
- tính thành thạo $n!$, $A_n^k$ và $C_n^k$ cùng tính chất đối xứng $C_n^k = C_n^{n-k}$;
- vận dụng vào các bài toán chọn nhóm, xếp hàng có điều kiện, lập số, bài toán "ít nhất" và đếm hình học.

</div>

## Bài toán mở đầu

Một lớp học có $10$ học sinh tình nguyện tham gia ban tổ chức ngoại khoá.
- **Tình huống A:** Cô giáo cần chọn $3$ bạn để giao $3$ nhiệm vụ khác nhau: *Trưởng nhóm*, *Thư kí* và *Hậu cần* (mỗi bạn một nhiệm vụ).
- **Tình huống B:** Cô giáo cần chọn một *tổ trực nhật gồm $3$ bạn* có nhiệm vụ giống hệt nhau.

**Câu hỏi:** Tại sao cùng là chọn $3$ bạn từ $10$ người, nhưng số cách ở tình huống A lại nhiều gấp đúng $6$ lần số cách ở tình huống B?

## Trực giác và Khám phá

Để hiểu bản chất của $P_n$, $A_n^k$ và $C_n^k$, hãy tưởng tượng quá trình chọn $k$ người từ $n$ người và xếp vào $k$ chiếc ghế có đánh số $1, 2, \dots, k$:

1. Nếu lấy **tất cả $n$ người** xếp vào $n$ chiếc ghế (hoán vị $P_n$): ghế $1$ có $n$ lựa chọn, ghế $2$ còn $n - 1$ lựa chọn,..., ghế cuối còn $1$ lựa chọn. Theo quy tắc nhân ta có $P_n = n! = n(n - 1)\cdots 2 \cdot 1$.
2. Nếu chỉ lấy **$k$ người** trong $n$ người để xếp vào $k$ chiếc ghế đánh số (**chỉnh hợp $A_n^k$**): quá trình dừng lại sau $k$ bước nhân, tức $n(n - 1)\cdots(n - k + 1) = \dfrac{n!}{(n - k)!}$.
3. Bây giờ, xoá hết số thứ tự trên $k$ chiếc ghế đi để biến $k$ người thành một **nhóm không phân biệt vai trò** (**tổ hợp $C_n^k$**): với mỗi nhóm $k$ người cố định, ta có $k!$ cách đổi chỗ $k$ người đó cho nhau mà vẫn cho cùng một nhóm. Vì thế mỗi tổ hợp đã bị đếm lặp $k!$ lần trong chỉnh hợp! Chia cho $k!$ ta có ngay:

$$C_n^k = \dfrac{A_n^k}{k!} = \dfrac{n!}{k!(n - k)!}.$$

Quay lại bài toán mở đầu: với $k = 3$, mỗi nhóm $3$ bạn có $3! = 6$ cách phân công vào $3$ chức vụ, nên số cách ở tình huống A gấp đúng $6$ lần tình huống B!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định nghĩa 1 (Hoán vị, Chỉnh hợp, Tổ hợp).** Cho tập hợp $A$ gồm $n$ phần tử ($n \ge 1$):

1. **Hoán vị ($P_n$):** Mỗi kết quả của sự sắp xếp thứ tự **tất cả** $n$ phần tử của tập $A$ gọi là một hoán vị của $n$ phần tử đó:
   $$P_n = n! = 1 \cdot 2 \cdot \ldots \cdot n \qquad (\text{quy ước } 0! = 1).$$
2. **Chỉnh hợp ($A_n^k$, với $1 \le k \le n$):** Mỗi kết quả của việc lấy $k$ phần tử khác nhau từ $n$ phần tử và **sắp xếp chúng theo một thứ tự nhất định** gọi là một chỉnh hợp chập $k$ của $n$ phần tử:
   $$A_n^k = \dfrac{n!}{(n - k)!} = n(n - 1)\cdots(n - k + 1).$$
3. **Tổ hợp ($C_n^k$, với $0 \le k \le n$):** Mỗi tập con gồm $k$ phần tử được lấy ra từ $n$ phần tử (**không quan tâm thứ tự**) gọi là một tổ hợp chập $k$ của $n$ phần tử:
   $$C_n^k = \dfrac{n!}{k!(n - k)!} = \dfrac{A_n^k}{k!} \qquad (\text{với } C_n^0 = C_n^n = 1).$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo phân biệt trong $3$ giây:**

- Lấy **hết** $n$ phần tử rồi xếp thứ tự $\to$ **Hoán vị ($P_n$)**.
- Lấy **$k$** phần tử **có phân biệt thứ tự** (chức vụ khác nhau, giải Nhất – Nhì – Ba, lập số có các chữ số khác nhau) $\to$ **Chỉnh hợp ($A_n^k$)**.
- Lấy **$k$** phần tử **không phân biệt thứ tự** (chọn ban đại diện cùng vai trò, bốc $k$ viên bi cùng lúc, nối đoạn thẳng, chọn $3$ đỉnh lập tam giác) $\to$ **Tổ hợp ($C_n^k$)**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Đếm lặp khi vừa chọn vừa chia nhóm:** Khi chọn $5$ bạn gồm $3$ nam và $2$ nữ, không dùng $A_6^3$ hay $A_4^2$ vì trong nhóm không có chức vụ; phải dùng $C_6^3 \cdot C_4^2$.
- **Quên loại trừ các cạnh khi đếm đường chéo đa giác:** Chọn $2$ đỉnh từ $n$ đỉnh cho $C_n^2$ đoạn thẳng (gồm cả cạnh và đường chéo), muốn tìm số đường chéo phải trừ đi $n$ cạnh: $C_n^2 - n$.
- **Xếp khối đứng cạnh nhau mà quên hoán vị nội bộ:** Khi "buộc" $3$ bạn nữ thành $1$ khối, ngoài $5!$ cách xếp tổng thể phải nhân thêm $3!$ cách đổi chỗ $3$ bạn nữ bên trong khối đó.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chọn nhóm hỗn hợp bằng tổ hợp và quy tắc nhân).** Một tổ có $6$ nam và $4$ nữ. Có bao nhiêu cách chọn một đội văn nghệ gồm $5$ bạn sao cho có đúng $3$ nam và $2$ nữ?

*Lời giải.*

- Chọn $3$ bạn nam từ $6$ bạn nam (không xếp thứ tự): $C_6^3 = \dfrac{6 \cdot 5 \cdot 4}{3!} = 20$ cách.
- Chọn $2$ bạn nữ từ $4$ bạn nữ (không xếp thứ tự): $C_4^2 = \dfrac{4 \cdot 3}{2!} = 6$ cách.

Theo quy tắc nhân, số cách chọn đội văn nghệ là $20 \cdot 6 = 120$ cách.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hoán vị có điều kiện — đứng cạnh nhau).** Có $4$ bạn nam và $3$ bạn nữ xếp thành một hàng ngang. Có bao nhiêu cách xếp sao cho $3$ bạn nữ luôn đứng cạnh nhau?

*Lời giải.*

Ta dùng phương pháp "buộc" $3$ bạn nữ thành một khối $X$:
- **Bước 1:** Xếp khối $X$ cùng $4$ bạn nam (tổng cộng $5$ phần tử) thành hàng ngang: có $P_5 = 5! = 120$ cách.
- **Bước 2:** Hoán vị $3$ bạn nữ bên trong khối $X$: có $P_3 = 3! = 6$ cách.

Theo quy tắc nhân, có tất cả $120 \cdot 6 = 720$ cách xếp thoả mãn.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phân biệt chỉnh hợp trong lập số và tổ hợp trong hình học).**
a) Từ $7$ chữ số $\{1; 2; 3; 4; 5; 6; 7\}$, lập được bao nhiêu số tự nhiên có $4$ chữ số đôi một khác nhau?
b) Cho một đa giác lồi $10$ đỉnh. Hỏi đa giác đó có bao nhiêu đường chéo?

*Lời giải.*

a) Mỗi số có $4$ chữ số khác nhau là một **chỉnh hợp** chập $4$ của $7$ chữ số (vì đổi thứ tự chữ số sẽ ra số mới):

$$A_7^4 = 7 \cdot 6 \cdot 5 \cdot 4 = 840\text{ số}.$$

b) Cứ chọn $2$ đỉnh bất kì trong $10$ đỉnh (không phân biệt thứ tự) ta được $1$ đoạn thẳng (có thể là cạnh hoặc đường chéo): có $C_{10}^2 = \dfrac{10 \cdot 9}{2} = 45$ đoạn thẳng.
Trừ đi $10$ cạnh của đa giác, số đường chéo là $45 - 10 = 35$ đường chéo.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán "ít nhất" bằng phần bù và chia trường hợp).** Một hộp đựng $5$ viên bi đỏ và $4$ viên bi xanh. Lấy ngẫu nhiên $3$ viên bi. Có bao nhiêu cách lấy được **ít nhất $1$ viên bi đỏ**?

*Lời giải.*

*Cách 1 (Dùng phần bù — nhanh nhất):*
- Tổng số cách lấy $3$ bi bất kì từ $9$ bi là $C_9^3 = \dfrac{9 \cdot 8 \cdot 7}{6} = 84$ cách.
- Số cách lấy $3$ bi **không có bi đỏ nào** (tức lấy cả $3$ bi xanh) là $C_4^3 = 4$ cách.
- Số cách lấy được ít nhất $1$ bi đỏ là: $84 - 4 = 80$ cách.

*Cách 2 (Chia trường hợp để kiểm chứng):*
- $1$ đỏ, $2$ xanh: $C_5^1 \cdot C_4^2 = 5 \cdot 6 = 30$ cách.
- $2$ đỏ, $1$ xanh: $C_5^2 \cdot C_4^1 = 10 \cdot 4 = 40$ cách.
- $3$ đỏ, $0$ xanh: $C_5^3 = 10$ cách.
Tổng cộng: $30 + 40 + 10 = 80$ cách.
</div>

## Ứng dụng

- **Tính xác suất cổ điển:** Xác suất của một biến cố chính là tỉ số giữa số kết quả thuận lợi và số kết quả đồng khả năng — cả tử và mẫu đều được tính trực tiếp bằng hoán vị, chỉnh hợp và tổ hợp.
- **Lập lịch thi đấu và xếp cặp:** Các giải thể thao vòng tròn một lượt ($C_n^2$ trận) hay phân bảng đấu đều dựa trên công thức tổ hợp để bảo đảm công bằng và đủ cặp.
- **Mã hoá và kiểm tra lỗi dữ liệu:** Trong khoa học máy tính, số tập con kích thước $k$ từ $n$ bit ($C_n^k$) giúp tính số mẫu lỗi có thể xảy ra và thiết kế mã sửa lỗi cho truyền dẫn dữ liệu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa phân biệt hoán vị, chỉnh hợp và tổ hợp]({{ site.baseurl }}/public/images/chapter40/ex_40_02_perm_comb.svg)

1. Tính giá trị của $P_6$, $A_8^3$ và $C_9^4$.

<details markdown="1">
<summary>Đáp án</summary>

- $P_6 = 6! = 720$.
- $A_8^3 = 8 \cdot 7 \cdot 6 = 336$.
- $C_9^4 = \dfrac{9 \cdot 8 \cdot 7 \cdot 6}{4 \cdot 3 \cdot 2 \cdot 1} = 126$.

</details>

2. Một câu lạc bộ có $12$ thành viên. Có bao nhiêu cách bầu ra $1$ chủ tịch, $1$ phó chủ tịch và $1$ thư kí (mỗi người chỉ giữ tối đa $1$ chức vụ)?

<details markdown="1">
<summary>Đáp án</summary>

Vì $3$ chức vụ khác nhau (có phân biệt thứ tự vai trò), số cách chọn là chỉnh hợp chập $3$ của $12$:

$$A_{12}^3 = 12 \cdot 11 \cdot 10 = 1\,320\text{ cách}.$$

</details>

### Bậc 2: Hiểu khái niệm

1. Không dùng phép biến đổi công thức giai thừa, hãy giải thích bằng ý nghĩa đếm vì sao $C_n^k = C_n^{n-k}$ với mọi $0 \le k \le n$.

<details markdown="1">
<summary>Đáp án</summary>

Mỗi lần bạn chọn $k$ phần tử từ $n$ phần tử để **giữ lại**, tự động có đúng $n - k$ phần tử còn lại bị **bỏ ra**. Do đó số cách chọn $k$ phần tử giữ lại hoàn toàn bằng số cách chọn $n - k$ phần tử bỏ ra, tức là $C_n^k = C_n^{n-k}$.

</details>

2. Tại sao câu hỏi *"Chọn $3$ bạn từ $10$ bạn đi thi học sinh giỏi ở $3$ môn Toán, Vật lí, Hoá học (mỗi bạn thi đúng $1$ môn)"* phải dùng chỉnh hợp $A_{10}^3$ chứ không dùng tổ hợp $C_{10}^3$?

<details markdown="1">
<summary>Đáp án</summary>

Vì ba môn thi khác nhau nên việc bạn An thi Toán, bạn Bình thi Lí khác với việc bạn An thi Lí, bạn Bình thi Toán — tức là có phân biệt thứ tự gán cho từng môn. Do đó đây là chỉnh hợp $A_{10}^3$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Giải phương trình tìm số tự nhiên $n$ ($n \ge 2$): $A_n^2 + C_n^2 = 30$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $A_n^2 = n(n - 1)$ và $C_n^2 = \dfrac{n(n - 1)}{2}$.
Phương trình trở thành:

$$n(n - 1) + \dfrac{n(n - 1)}{2} = 30 \iff \dfrac{3}{2}n(n - 1) = 30 \iff n(n - 1) = 20 \iff n^2 - n - 20 = 0.$$

Giải ra $n = 5$ (nhận vì $n \ge 2$) hoặc $n = -4$ (loại). Vậy $n = 5$.

</details>

2. Có $5$ cuốn sách Toán khác nhau và $4$ cuốn sách Văn khác nhau. Có bao nhiêu cách xếp tất cả $9$ cuốn sách lên một kệ dài sao cho **không có hai cuốn sách Văn nào đứng cạnh nhau**?

<details markdown="1">
<summary>Đáp án</summary>

Dùng phương pháp "vách ngăn" (chèn khe):
- **Bước 1:** Xếp $5$ cuốn sách Toán lên kệ: có $5! = 120$ cách.
- **Bước 2:** Giữa $5$ cuốn sách Toán và ở hai đầu tạo ra tất cả $6$ khe trống. Để không có hai cuốn sách Văn nào kề nhau, ta chọn $4$ khe trong $6$ khe đó để xếp $4$ cuốn sách Văn (có thứ tự): có $A_6^4 = 6 \cdot 5 \cdot 4 \cdot 3 = 360$ cách.

Theo quy tắc nhân, số cách xếp thoả mãn là $120 \cdot 360 = 43\,200$ cách.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh ba công thức đếm qua bảng sau rồi trả lời câu hỏi: Khi nào một bài toán chọn nhóm lại cần nhân nhiều tổ hợp $C_{n_1}^{k_1} \cdot C_{n_2}^{k_2}$, và khi nào cần dùng phần bù?

| Công thức | Kí hiệu | Số phần tử lấy ra | Có phân biệt thứ tự? | Giá trị |
| :--- | :--- | :--- | :--- | :--- |
| Hoán vị | $P_n$ | Tất cả $n$ phần tử | Có | $n!$ |
| Chỉnh hợp | $A_n^k$ | $k$ trong $n$ phần tử | Có | $\dfrac{n!}{(n - k)!}$ |
| Tổ hợp | $C_n^k$ | $k$ trong $n$ phần tử | Không | $\dfrac{n!}{k!(n - k)!}$ |

<details markdown="1">
<summary>Đáp án</summary>

Ta nhân nhiều tổ hợp $C_{n_1}^{k_1} \cdot C_{n_2}^{k_2}$ khi đề bài ấn định **chính xác** số lượng cần lấy từ mỗi loại (ví dụ đúng $3$ nam và $2$ nữ). Ngược lại, khi đề bài dùng các từ khoá *"ít nhất"*, *"nhiều nhất"* hoặc *"không cùng màu"* (làm xuất hiện nhiều trường hợp nhỏ), dùng **phần bù** (lấy tổng tất cả trừ đi trường hợp trái ngược đơn giản nhất) thường nhanh và tránh sót trường hợp hơn hẳn.

</details>

### Bậc 5: Khám phá mở rộng

Chọn một phần tử đặc biệt $x_0$ trong một tập hợp gồm $n$ phần tử ($n \ge 2$). Hãy dùng lập luận đếm (chia các tập con $k$ phần tử thành hai loại: loại **có chứa** $x_0$ và loại **không chứa** $x_0$) để tự chứng minh đẳng thức **Pascal**:

$$C_n^k = C_{n-1}^{k-1} + C_{n-1}^k \qquad (1 \le k \le n - 1).$$

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Có bao nhiêu cách xếp $5$ quyển sách khác nhau thành một hàng ngang trên kệ?

<details>
<summary>Đáp án</summary>

Hoán vị $5$ phần tử: $P_5 = 5! = 120$ cách.

</details>

**Bài tập 2 (Thông hiểu).** Trên đường tròn cho $8$ điểm phân biệt. Hỏi vẽ được bao nhiêu tam giác có $3$ đỉnh lấy từ $8$ điểm đó?

<details>
<summary>Đáp án</summary>

Không có $3$ điểm nào trên đường tròn thẳng hàng, cứ chọn $3$ điểm bất kì không phân biệt thứ tự sẽ tạo thành $1$ tam giác: $C_8^3 = \dfrac{8 \cdot 7 \cdot 6}{6} = 56$ tam giác.

</details>

**Bài tập 3 (Vận dụng).** Một giải bóng đá có $10$ đội tham gia thi đấu vòng tròn một lượt (hai đội bất kì gặp nhau đúng $1$ trận). Tính tổng số trận đấu của giải.

<details>
<summary>Đáp án</summary>

Mỗi trận đấu là một cách chọn $2$ đội từ $10$ đội (không phân biệt thứ tự): $C_{10}^2 = \dfrac{10 \cdot 9}{2} = 45$ trận.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hoán vị ($P_n = n!$):** Xếp thứ tự tất cả $n$ phần tử.
- **Chỉnh hợp ($A_n^k = \dfrac{n!}{(n-k)!}$):** Chọn $k$ phần tử trong $n$ phần tử **có phân biệt thứ tự**.
- **Tổ hợp ($C_n^k = \dfrac{n!}{k!(n-k)!}$):** Chọn $k$ phần tử trong $n$ phần tử **không phân biệt thứ tự**, với $C_n^k = C_n^{n-k}$.
</div>
