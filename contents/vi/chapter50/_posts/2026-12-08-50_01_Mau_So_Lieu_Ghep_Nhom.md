---
layout: post
title: "Mẫu số liệu ghép nhóm"
chapter: '50'
order: 1
lang: vi
categories:
- chapter50
lesson_type: required
excerpt: "Cách xác định giá trị đại diện của mỗi nhóm, quy tắc ghép nhóm mẫu số liệu thô và tính chất bảo toàn thông tin."
---

Ở lớp 9 ta đã làm quen với bảng tần số ghép nhóm dạng $[a_i; a_{i+1})$. Sang lớp 11, để tính toán được số trung bình, trung vị, tứ phân vị hay phương sai trên bảng ghép nhóm mà không cần nhìn lại dữ liệu thô ban đầu, ta cần quy ước mỗi nhóm bởi một **giá trị đại diện** — chính là trung điểm của nhóm đó!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **giá trị đại diện $c_i$** và **độ dài nhóm $L_i$** của từng nửa khoảng $[a_i; a_{i+1})$;
- chuyển đổi một mẫu số liệu thô thành bảng tần số ghép nhóm chuẩn xác;
- ghép nhóm các bảng có đầu mút rời rạc (ví dụ số nguyên) bằng cách **hiệu chỉnh biên**.

</div>

## Bài toán mở đầu

Trong đợt kiểm tra sức khỏe đầu năm, giáo viên thể dục đo chiều cao (theo $\text{cm}$) của $40$ học sinh lớp 11 và ghi được một danh sách dài gồm $40$ con số nằm từ $151\text{ cm}$ đến $178\text{ cm}$. Để bảng báo cáo gọn gàng và dễ nhìn ra phân bố chiều cao của lớp, thầy giáo dự định chia thành các nhóm có độ dài $5\text{ cm}$ như `150–155`, `155–160`, `160–165`... Nhưng khi bắt tay vào đếm, thầy gặp ngay hai vướng mắc: các bạn cao đúng $160\text{ cm}$ sẽ đếm vào nhóm `155–160` hay `160–165`, và một khi đã gom lại thành bảng thì làm sao tính chiều cao trung bình khi không còn từng con số riêng lẻ?

**Câu hỏi:** Ta phải kí hiệu các nhóm như thế nào để mọi số liệu không bị đếm trùng hay bỏ sót, và chọn giá trị nào đại diện cho mỗi nhóm để tính toán?

## Trực giác và Khám phá

Bí quyết để không bao giờ đếm trùng ở ranh giới nằm ở kí hiệu **nửa khoảng $[a_i; a_{i+1})$**:
- Dấu ngoặc vuông `[` ở đầu mút trái $a_i$ nghĩa là **lấy cả** $a_i$ ($x \ge a_i$).
- Dấu ngoặc tròn `)` ở đầu mút phải $a_{i+1}$ nghĩa là **không lấy** $a_{i+1}$ ($x < a_{i+1}$).

Nhờ quy ước này, một học sinh cao đúng $160\text{ cm}$ chắc chắn không thuộc $[155; 160)$ mà rơi vào đúng một nhóm duy nhất là $[160; 165)$! Riêng nhóm cuối cùng chứa giá trị lớn nhất $x_{\max}$ có thể viết dưới dạng đoạn đóng $[a_k; a_{k+1}]$ nếu $x_{\max} = a_{k+1}$ (hoặc mở rộng thêm một nhóm nếu muốn giữ nguyên nửa khoảng).

Thế còn trường hợp dữ liệu là **số nguyên rời rạc** (chẳng hạn số lỗi sai hoặc điểm số nguyên) được cho dưới dạng các khoảng rời nhau như `1–3`, `4–6`, `7–9`? Giữa $3$ và $4$ có một khoảng trống rộng $1$ đơn vị. Để bảng ghép nhóm trở thành một dải liên tục phục vụ việc tính trung vị và mốt ở bài sau, ta thực hiện **hiệu chỉnh biên**: lùi đầu mút trái đi $0{,}5$ và tiến đầu mút phải thêm $0{,}5$. Khi đó `1–3` trở thành $[0{,}5; 3{,}5)$, `4–6` trở thành $[3{,}5; 6{,}5)$ — các khoảng khít nhau hoàn toàn mà vẫn chứa đúng các số nguyên ban đầu!

Cuối cùng, khi không còn dữ liệu thô, ta giả định các phần tử trong nhóm $[a_i; a_{i+1})$ phân bố đều quanh trung điểm $c_i = \dfrac{a_i + a_{i+1}}{2}$, gọi là **giá trị đại diện** của nhóm.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mẫu số liệu ghép nhóm và giá trị đại diện).** Mẫu số liệu ghép nhóm thường được trình bày dưới dạng bảng thống kê gồm $k$ nhóm là các nửa khoảng liên tiếp $[a_1; a_2)$, $[a_2; a_3)$, ..., $[a_k; a_{k+1})$ với tần số tương ứng là $m_1, m_2, \ldots, m_k$ (cỡ mẫu $n = m_1 + m_2 + \ldots + m_k$). Với nhóm thứ $i$ là $[a_i; a_{i+1})$:
- **Độ dài nhóm:** $L_i = a_{i+1} - a_i$.
- **Giá trị đại diện:** là trung bình cộng hai đầu mút:

$$c_i = \dfrac{a_i + a_{i+1}}{2}.$$
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc ghép nhóm một mẫu số liệu thô.**
1. Xác định khoảng biến thiên $R = x_{\max} - x_{\min}$.
2. Chia miền chứa dữ liệu thành $k$ nhóm có độ dài bằng nhau (thường chọn $k$ từ $5$ đến $20$ tùy cỡ mẫu, và độ dài $L$ là số đẹp sao cho $k \cdot L > R$).
3. Đếm số phần tử rơi vào từng nửa khoảng $[a_i; a_{i+1})$ (kiểm tra tổng tần số $\sum m_i = n$).
4. Nếu bảng ban đầu có các nhóm số nguyên rời rạc dạng `[u; v]` và `[v+1; w]`, hiệu chỉnh thành các nửa khoảng liên tiếp $[u - 0{,}5;\; v + 0{,}5)$, $[v + 0{,}5;\; w + 0{,}5)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Đếm nhầm giá trị tại đầu mút:** Với nửa khoảng $[20; 30)$, số $20$ thuộc nhóm này nhưng số $30$ lại thuộc nhóm kế tiếp $[30; 40)$.
- **Quên hiệu chỉnh biên đối với bảng số nguyên:** Nếu giữ nguyên bảng rời rạc `1–5`, `6–10` mà tính độ dài nhóm là $5 - 1 = 4$ là **sai**. Sau khi hiệu chỉnh thành $[0{,}5; 5{,}5)$ và $[5{,}5; 10{,}5)$, độ dài đúng của mỗi nhóm là $5{,}5 - 0{,}5 = 5$ (chứa $5$ số nguyên: $1, 2, 3, 4, 5$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Xác định giá trị đại diện và độ dài nhóm).** Cho bảng chiều cao ($\text{cm}$) của $30$ cây giống:
$[10; 20)$ ($6$ cây), $[20; 30)$ ($14$ cây), $[30; 40)$ ($10$ cây).
Tính độ dài nhóm và giá trị đại diện của từng nhóm.

**Lời giải.**
Các nhóm đều có độ dài bằng nhau: $20 - 10 = 30 - 20 = 40 - 30 = 10\text{ cm}$.
Giá trị đại diện của ba nhóm lần lượt là:

$$c_1 = \dfrac{10 + 20}{2} = 15, \qquad c_2 = \dfrac{20 + 30}{2} = 25, \qquad c_3 = \dfrac{30 + 40}{2} = 35.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Ghép nhóm từ mẫu số liệu thô).** Cân nặng ($\text{kg}$) của $24$ học sinh lớp 11 được ghi lại như sau:
`46, 48, 49, 50, 51, 52, 52, 53, 54, 54, 55, 55, 56, 57, 58, 58, 59, 59, 60, 61, 62, 63, 64, 65`.
Hãy lập bảng tần số ghép nhóm gồm $4$ nhóm: $[45; 50)$, $[50; 55)$, $[55; 60)$, $[60; 65]$ và nêu giá trị đại diện mỗi nhóm.

**Lời giải.**
Đếm các giá trị thuộc từng nhóm (lưu ý $50$ vào nhóm $2$, $55$ vào nhóm $3$, $60$ và $65$ vào nhóm $4$):

| Nhóm cân nặng ($\text{kg}$) | Giá trị đại diện ($c_i$) | Số học sinh ($m_i$) |
| :--- | :---: | :---: |
| $[45; 50)$ | $47{,}5$ | $3$ (`46, 48, 49`) |
| $[50; 55)$ | $52{,}5$ | $7$ (`50, 51, 52, 52, 53, 54, 54`) |
| $[55; 60)$ | $57{,}5$ | $8$ (`55, 55, 56, 57, 58, 58, 59, 59`) |
| $[60; 65]$ | $62{,}5$ | $6$ (`60, 61, 62, 63, 64, 65`) |

Kiểm tra tổng tần số: $3 + 7 + 8 + 6 = 24$ (khớp với cỡ mẫu).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hiệu chỉnh biên cho bảng số liệu nguyên).** Thời gian chờ khám bệnh (tính bằng phút, làm tròn đến hàng đơn vị) của bệnh nhân được thống kê theo các khoảng: `1–5`, `6–10`, `11–15`, `16–20`. Hãy hiệu chỉnh thành các nhóm nửa khoảng liên tiếp và tìm độ dài, giá trị đại diện mỗi nhóm.

**Lời giải.**
Giảm đầu mút trái $0{,}5$ và tăng đầu mút phải $0{,}5$, ta thu được các nhóm liên tiếp:
- $[0{,}5; 5{,}5)$: độ dài $5$, giá trị đại diện $c_1 = \dfrac{0{,}5 + 5{,}5}{2} = 3$;
- $[5{,}5; 10{,}5)$: độ dài $5$, giá trị đại diện $c_2 = \dfrac{5{,}5 + 10{,}5}{2} = 8$;
- $[10{,}5; 15{,}5)$: độ dài $5$, giá trị đại diện $c_3 = \dfrac{10{,}5 + 15{,}5}{2} = 13$;
- $[15{,}5; 20{,}5)$: độ dài $5$, giá trị đại diện $c_4 = \dfrac{15{,}5 + 20{,}5}{2} = 18$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tần số tích luỹ và tỉ lệ phần trăm).** Từ bảng chiều cao $30$ cây giống ở Ví dụ 1, hãy lập thêm cột tần số tích luỹ và tần số tương đối (tỉ lệ $\%$).

**Lời giải.**

| Nhóm chiều cao ($\text{cm}$) | Tần số ($m_i$) | Tần số tích luỹ | Tần số tương đối |
| :--- | :---: | :---: | :---: |
| $[10; 20)$ | $6$ | $6$ | $6/30 = 20{,}0\%$ |
| $[20; 30)$ | $14$ | $6 + 14 = 20$ | $14/30 \approx 46{,}7\%$ |
| $[30; 40)$ | $10$ | $20 + 10 = 30$ | $10/30 \approx 33{,}3\%$ |
</div>

## Ứng dụng

- **Y tế và nhân trắc học:** Các biểu đồ phát triển chiều cao, cân nặng trẻ em hay thống kê chỉ số đường huyết đều được phân thành các nhóm khoảng liên tiếp để bác sĩ dễ dàng xếp loại tình trạng sức khỏe.
- **Điều tra dân số và kinh tế:** Thống kê dân số theo tháp tuổi ($[0; 15)$, $[15; 60)$, $[60; 100)$) hay thu nhập theo khung bậc giúp nhà nước hoạch định chính sách an sinh xã hội.
- **Phân tích dữ liệu và biểu đồ Histogram:** Trong khoa học dữ liệu, ghép nhóm là bước bắt buộc để vẽ biểu đồ tần số (histogram) nhằm nhận diện nhanh dạng phân phối của tập dữ liệu lớn hàng triệu bản ghi.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ tần số mẫu số liệu ghép nhóm]({{ site.baseurl }}/public/images/chapter50/ex_50_01_grouped_hist.svg)

Cho bảng thống kê quãng đường ($\text{km}$) đi được của một mẫu xe điện sau mỗi lần sạc:
$[180; 200)$ ($5$ xe), $[200; 220)$ ($12$ xe), $[220; 240)$ ($18$ xe), $[240; 260)$ ($5$ xe).
Tìm cỡ mẫu $n$, độ dài của mỗi nhóm và giá trị đại diện của từng nhóm.

<details markdown="1">
<summary>Đáp án</summary>

- Cỡ mẫu: $n = 5 + 12 + 18 + 5 = 40$ xe.
- Độ dài mỗi nhóm: $20\text{ km}$.
- Giá trị đại diện lần lượt là: $190;\; 210;\; 230;\; 250$ ($\text{km}$).

</details>

### Bậc 2: Hiểu khái niệm

Một bảng khảo sát số sách đọc được trong năm của học sinh ghi các khoảng số nguyên là `0–3`, `4–7`, `8–11`, `12–15`. Một bạn học sinh viết lại thành $[0; 3)$, $[4; 7)$, $[8; 11)$, $[12; 15)$ rồi tính độ dài mỗi nhóm là $3$. Bạn đó làm đúng hay sai? Nếu sai, hãy sửa lại cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn đó làm **sai** ở hai chỗ: thứ nhất, viết $[0; 3)$ sẽ bỏ sót số $3$ (vì ngoặc tròn không lấy $3$); thứ hai, các khoảng $[0; 3)$ và $[4; 7)$ bị đứt quãng từ $3$ đến $4$.
Cách sửa đúng (hiệu chỉnh biên $\pm 0{,}5$): $[-0{,}5; 3{,}5)$, $[3{,}5; 7{,}5)$, $[7{,}5; 11{,}5)$, $[11{,}5; 15{,}5)$. Khi đó độ dài đúng của mỗi nhóm là $4$ (chứa đúng $4$ số nguyên mỗi nhóm).

</details>

### Bậc 3: Phân tích và Chứng minh

Cho mẫu số liệu thô gồm $16$ giá trị:
`11, 14, 15, 18, 19, 20, 22, 23, 25, 26, 28, 30, 31, 34, 35, 39`.
1. Tính khoảng biến thiên $R$ của mẫu số liệu trên.
2. Nếu muốn ghép mẫu trên thành $5$ nhóm có độ dài nguyên bằng nhau bắt đầu từ $10$ (dạng $[10; 10 + L)$, $[10 + L; 10 + 2L)$, ..., $[10 + 4L; 10 + 5L)$), nên chọn độ dài $L$ nhỏ nhất bằng bao nhiêu để phủ hết được cả $39$? Lập bảng tần số ghép nhóm tương ứng.

<details markdown="1">
<summary>Đáp án</summary>

1. $R = 39 - 11 = 28$.
2. Với điểm bắt đầu là $10$, mốc kết thúc của $5$ nhóm là $10 + 5L$. Để phủ hết giá trị $39$ (với nửa khoảng không lấy đầu mút phải), ta cần $10 + 5L > 39 \iff 5L > 29 \iff L > 5{,}8$. Vì $L$ nguyên nên chọn $L = 6$.
   Ta có $5$ nhóm:
   - $[10; 16)$: `11, 14, 15` $\to 3$.
   - $[16; 22)$: `18, 19, 20` $\to 3$.
   - $[22; 28)$: `22, 23, 25, 26` $\to 4$.
   - $[28; 34)$: `28, 30, 31` $\to 3$.
   - $[34; 40)$: `34, 35, 39` $\to 3$. (Tổng $3 + 3 + 4 + 3 + 3 = 16$.)

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh ưu và nhược điểm giữa việc giữ nguyên **mẫu số liệu thô** và việc chuyển sang **mẫu số liệu ghép nhóm**. Tại sao khi ghép nhóm càng ít nhóm (độ dài nhóm quá lớn) thì việc phân tích dữ liệu lại mất độ chính xác?

<details markdown="1">
<summary>Đáp án</summary>

| Tiêu chí | Mẫu số liệu thô | Mẫu số liệu ghép nhóm |
| :--- | :--- | :--- |
| Độ chính xác | Tuyệt đối, giữ nguyên từng giá trị | Gần đúng (mất chi tiết bên trong nhóm) |
| Khả năng trực quan | Khó đọc khi $n$ lớn (hàng trăm, nghìn số) | Gọn gàng, dễ thấy xu hướng phân bố |
| Tính toán | Tốn công nếu tính tay khi $n$ lớn | Nhanh gọn qua giá trị đại diện $c_i$ |

Khi ghép quá ít nhóm (độ dài nhóm quá lớn), tất cả các giá trị chênh lệch bên trong một nhóm rộng đều bị quy về chung một giá trị đại diện $c_i$, làm sai số ước lượng tăng lên và che lấp các đặc điểm chi tiết (như hai đỉnh phân bố) của dữ liệu.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta chia cùng một mẫu số liệu thô thành $2$ bảng ghép nhóm khác nhau (một bảng có độ dài nhóm $L = 5$, một bảng có độ dài nhóm $L = 10$), thì số trung bình tính từ hai bảng đó có nhất thiết bằng nhau và bằng số trung bình của mẫu thô ban đầu không?
2. Trong thực tế thống kê thu nhập dân cư, nhóm cuối cùng thường được viết mở hoàn toàn là "Trên $100$ triệu đồng" thay vì $[100; 120)$. Khi gặp một nhóm mở như vậy, ta có tính được giá trị đại diện $c_i$ và số trung bình $\overline{x}$ không? Nếu không, nên dùng số đặc trưng nào (trung vị hay số trung bình)?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm giá trị đại diện của nhóm $[150; 160)$ và độ dài của nhóm đó.

<details markdown="1">
<summary>Đáp án</summary>

Giá trị đại diện: $c = \dfrac{150 + 160}{2} = 155$. Độ dài nhóm: $160 - 150 = 10$.

</details>

**Bài tập 2 (Thông hiểu).** Thời gian truy cập Internet mỗi ngày (phút) của $20$ học sinh:
`15, 25, 32, 40, 45, 50, 55, 62, 68, 70, 72, 75, 80, 85, 92, 95, 105, 110, 115, 118`.
Ghép mẫu trên thành $4$ nhóm: $[0; 30)$, $[30; 60)$, $[60; 90)$, $[90; 120]$.

<details markdown="1">
<summary>Đáp án</summary>

- $[0; 30)$: `15, 25` $\to 2$.
- $[30; 60)$: `32, 40, 45, 50, 55` $\to 5$.
- $[60; 90)$: `62, 68, 70, 72, 75, 80, 85` $\to 7$.
- $[90; 120]$: `92, 95, 105, 110, 115, 118` $\to 6$. (Tổng $2 + 5 + 7 + 6 = 20$.)

</details>

**Bài tập 3 (Vận dụng).** Hãy hiệu chỉnh các khoảng điểm nguyên `1-2`, `3-4`, `5-6`, `7-8`, `9-10` thành các nhóm nửa khoảng liên tiếp nhau và nêu giá trị đại diện mỗi nhóm.

<details markdown="1">
<summary>Đáp án</summary>

Hiệu chỉnh mỗi đầu mút $0{,}5$: $[0{,}5; 2{,}5)$, $[2{,}5; 4{,}5)$, $[4{,}5; 6{,}5)$, $[6{,}5; 8{,}5)$, $[8{,}5; 10{,}5)$.
Giá trị đại diện lần lượt là: $1{,}5;\; 3{,}5;\; 5{,}5;\; 7{,}5;\; 9{,}5$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhóm $[a_i; a_{i+1})$ có **độ dài** $a_{i+1} - a_i$ và **giá trị đại diện** $c_i = \dfrac{a_i + a_{i+1}}{2}$.
- Nửa khoảng $[a_i; a_{i+1})$ lấy đầu mút trái $a_i$ và không lấy đầu mút phải $a_{i+1}$ giúp tránh đếm trùng.
- Với các khoảng số nguyên rời rạc, luôn **hiệu chỉnh biên $\pm 0{,}5$** để tạo thành dãy nửa khoảng liên tiếp trước khi tính toán.
</div>
