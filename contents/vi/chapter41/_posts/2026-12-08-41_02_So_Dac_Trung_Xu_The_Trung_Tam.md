---
layout: post
title: "Các số đặc trưng đo xu thế trung tâm"
chapter: '41'
order: 2
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Cách tính và ý nghĩa của số trung bình cộng, trung vị (Me), tứ phân vị (Q1, Q2, Q3) và mốt (Mo) của mẫu số liệu."
---

Lương của $4$ nhân viên trong một nhóm lần lượt là $8, 9, 10, 11$ triệu đồng, còn của giám đốc là $100$ triệu đồng. Nếu tính **số trung bình**, mức lương "trung bình" của nhóm vọt lên $27{,}6$ triệu đồng — con số này không phản ánh đúng thu nhập của đa số nhân viên! Lúc này, **trung vị** ($10$ triệu) và **tứ phân vị** sẽ cho bức tranh trung thực hơn nhiều.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **số trung bình cộng** ($\overline{x}$), **trung vị** ($M_e$), **tứ phân vị** ($Q_1, Q_2, Q_3$) và **mốt** ($M_o$) cho mẫu số liệu;
- giải thích ý nghĩa của từng số đặc trưng và biết khi nào nên dùng **trung vị** hay **mốt** thay cho số trung bình.

</div>

## Bài toán mở đầu

Khi đọc tin tuyển dụng của một công ty khởi nghiệp gồm $5$ người, ứng viên thấy dòng quảng cáo hấp dẫn: *"Thu nhập trung bình tại nhóm là $27{,}6$ triệu đồng/tháng."* Tuy nhiên, khi tìm hiểu kĩ, ứng viên phát hiện bảng lương thực tế của $5$ người là $8$, $9$, $10$, $11$ và $100$ triệu đồng.

**Câu hỏi:** Con số $27{,}6$ triệu đồng có bị tính sai không? Nếu không sai thì vì sao nó lại gây hiểu nhầm cho người đọc, và nên dùng số đặc trưng thống kê nào để mô tả đúng mức thu nhập phổ biến của nhóm?

## Trực giác và Khám phá

Để tóm tắt một dãy số liệu dài bằng một vài con số đại diện (gọi là **xu thế trung tâm**), thống kê học cung cấp $4$ công cụ với $4$ cách nhìn khác nhau:

1. **Số trung bình cộng ($\overline{x}$)** giống như **điểm cân bằng (trọng tâm)** trên một chiếc cầu bập bênh: mỗi số liệu là một quả cân đặt tại vị trí tương ứng. Nếu có một quả cân $100$ triệu đặt tít ở xa, điểm cân bằng lập tức bị kéo lệch mạnh về phía nó! Đó là lí do số trung bình rất nhạy cảm với các **giá trị bất thường (ngoại lai)**.
2. **Trung vị ($M_e$)** không quan tâm đến độ lớn của các số ở hai đầu, mà chỉ tìm giá trị đứng **chính giữa** sau khi đã xếp dãy số theo thứ tự tăng dần. Dù người thứ năm nhận $100$ triệu hay $1\,000$ triệu, người đứng chính giữa vẫn nhận $10$ triệu!
3. **Tứ phân vị ($Q_1, Q_2, Q_3$)** là bước mở rộng của trung vị: thay vì chỉ chia mẫu làm $2$ nửa tại $M_e$, ta chia mẫu đã sắp xếp thành **$4$ phần** có số lượng phần tử bằng nhau ($25\%$ – $25\%$ – $25\%$ – $25\%$). Nhìn vào bộ ba $(Q_1, Q_2, Q_3)$, ta biết ngay vùng $50\%$ số liệu ở giữa nằm từ $Q_1$ đến $Q_3$.
4. **Mốt ($M_o$)** đơn giản là giá trị **xuất hiện nhiều lần nhất** ("đắt hàng nhất"). Khác với trung bình và trung vị chỉ dùng cho số, mốt còn dùng được cho dữ liệu phi số (như màu xe bán chạy nhất, cỡ áo phổ biến nhất).

## Định nghĩa và Kết quả chính

Cho mẫu số liệu gồm $n$ giá trị, sau khi sắp xếp theo thứ tự **không giảm** $x_1 \le x_2 \le \ldots \le x_n$:

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Các số đặc trưng đo xu thế trung tâm).**
1. **Số trung bình cộng ($\overline{x}$):**

$$\overline{x} = \dfrac{x_1 + x_2 + \ldots + x_n}{n}.$$

2. **Trung vị ($M_e$):**
   - Nếu $n$ lẻ ($n = 2k + 1$): $M_e = x_{k+1}$ (giá trị đứng **chính giữa**).
   - Nếu $n$ chẵn ($n = 2k$): $M_e = \dfrac{x_k + x_{k+1}}{2}$ (**trung bình cộng** của hai giá trị đứng giữa).
3. **Tứ phân vị ($Q_1, Q_2, Q_3$):** Chia mẫu đã sắp xếp thành $4$ phần đều nhau:
   - **Tứ phân vị thứ hai ($Q_2$):** chính là trung vị $M_e$ của cả mẫu.
   - **Tứ phân vị thứ nhất ($Q_1$):** là trung vị của **nửa số liệu bên trái** $Q_2$ (không bao gồm $Q_2$ nếu $n$ lẻ).
   - **Tứ phân vị thứ ba ($Q_3$):** là trung vị của **nửa số liệu bên phải** $Q_2$ (không bao gồm $Q_2$ nếu $n$ lẻ).
4. **Mốt ($M_o$):** Giá trị có **tần số lớn nhất** trong mẫu số liệu (một mẫu có thể có một mốt, nhiều mốt hoặc không có mốt nếu mọi giá trị xuất hiện số lần như nhau).
</div>

<div class="textbook-statement" markdown="1">
**Tính số trung bình theo bảng tần số.** Nếu mẫu số liệu có $k$ giá trị khác nhau $x_1, x_2, \ldots, x_k$ với tần số tương ứng là $n_1, n_2, \ldots, n_k$ (tổng $n = n_1 + n_2 + \ldots + n_k$), thì:

$$\overline{x} = \dfrac{n_1 x_1 + n_2 x_2 + \ldots + n_k x_k}{n}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Quên sắp xếp mẫu số liệu trước khi tìm $M_e$ và $Q_1, Q_2, Q_3$:** Nếu lấy ngay số đứng giữa của dãy lộn xộn ban đầu, kết quả chắc chắn sai!
- **Xử lí nhầm phần tử giữa khi $n$ lẻ lúc tìm $Q_1, Q_3$:** Khi $n$ lẻ, phần tử đứng chính giữa $Q_2$ **không** được tính vào nửa trái hay nửa phải. Ví dụ mẫu có $7$ số thì $Q_2$ là số thứ $4$, nửa trái chỉ gồm $3$ số đầu và nửa phải chỉ gồm $3$ số cuối.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm tứ phân vị khi $n$ lẻ).** Tìm $Q_1, Q_2, Q_3$ của mẫu số liệu đã sắp xếp: `3, 5, 6, 7, 8, 10, 12` ($n = 7$).

**Lời giải.**
- Vì $n = 7$ lẻ nên số đứng chính giữa (thứ $4$) là $Q_2 = 7$.
- Nửa bên trái $Q_2$ gồm $3$ số `3, 5, 6` $\implies Q_1 = 5$.
- Nửa bên phải $Q_2$ gồm $3$ số `8, 10, 12` $\implies Q_3 = 10$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm tứ phân vị khi $n$ chẵn).** Tìm $Q_1, Q_2, Q_3$ của mẫu số liệu: `14, 6, 20, 8, 11, 4, 15, 9` ($n = 8$).

**Lời giải.**
Bước 1: Sắp xếp mẫu theo thứ tự không giảm: `4, 6, 8, 9, 11, 14, 15, 20`.
Bước 2: Vì $n = 8$ chẵn:
- $Q_2 = \dfrac{9 + 11}{2} = 10$.
- Nửa bên trái gồm $4$ số `4, 6, 8, 9` $\implies Q_1 = \dfrac{6 + 8}{2} = 7$.
- Nửa bên phải gồm $4$ số `11, 14, 15, 20` $\implies Q_3 = \dfrac{14 + 15}{2} = 14{,}5$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính số trung bình, trung vị và mốt từ bảng tần số).** Điểm kiểm tra $15$ phút môn Toán của $20$ học sinh được thống kê như sau:

| Điểm ($x_i$) | $6$ | $7$ | $8$ | $9$ | $10$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số học sinh ($n_i$) | $3$ | $6$ | $7$ | $3$ | $1$ |

Tính điểm trung bình $\overline{x}$, trung vị $M_e$ và mốt $M_o$.

**Lời giải.**
- Số trung bình:

$$\overline{x} = \dfrac{3 \cdot 6 + 6 \cdot 7 + 7 \cdot 8 + 3 \cdot 9 + 1 \cdot 10}{20} = \dfrac{18 + 42 + 56 + 27 + 10}{20} = \dfrac{153}{20} = 7{,}65.$$

- Trung vị: Có $n = 20$ số xếp tăng dần, hai số đứng giữa là số thứ $10$ và số thứ $11$. Cộng dồn tần số: có $3 + 6 = 9$ bạn đạt điểm $6$ hoặc $7$, nên từ bạn thứ $10$ đến bạn thứ $16$ đều đạt điểm $8$. Vậy $M_e = \dfrac{8 + 8}{2} = 8$.
- Mốt: Điểm $8$ có tần số lớn nhất ($7$ học sinh), nên $M_o = 8$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tác động của giá trị ngoại lai).** So sánh số trung bình và trung vị của hai mẫu lương (triệu đồng):
- Mẫu A: `8, 9, 10, 11, 12`
- Mẫu B: `8, 9, 10, 11, 100`

**Lời giải.**
- Mẫu A: $\overline{x}_A = \dfrac{8 + 9 + 10 + 11 + 12}{5} = 10$; $M_{e, A} = 10$.
- Mẫu B: $\overline{x}_B = \dfrac{8 + 9 + 10 + 11 + 100}{5} = 27{,}6$; $M_{e, B} = 10$.

Khi thay $12$ bằng giá trị ngoại lai $100$, số trung bình tăng vọt từ $10$ lên $27{,}6$, còn trung vị vẫn giữ nguyên là $10$ triệu đồng!
</div>

## Ứng dụng

- **Kinh tế và bất động sản:** Các báo cáo thu nhập hộ gia đình hay giá nhà đất thường dùng **trung vị** thay cho số trung bình để tránh bị bóp méo bởi một vài tỉ phú hoặc biệt thự siêu sang.
- **Quản lí bán lẻ và kho hàng:** Cửa hàng quần áo, giày dép dựa vào **mốt** để nhập số lượng lớn các kích cỡ bán chạy nhất, giúp tối ưu vốn lưu động và tránh tồn kho.
- **Giáo dục và đánh giá năng lực:** Tứ phân vị chia kết quả thi thành $4$ nhóm ($25\%$ thấp nhất dưới $Q_1$, $50\%$ ở giữa từ $Q_1$ đến $Q_3$, và $25\%$ cao nhất trên $Q_3$), giúp nhà trường dễ dàng xác định ngưỡng học bổng hoặc nhóm cần phụ đạo.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ hộp và tứ phân vị đo xu thế trung tâm]({{ site.baseurl }}/public/images/chapter41/ex_41_02_box_quartiles.svg)

Số giờ tự học trong một tuần của $9$ học sinh lần lượt là: `8, 12, 10, 14, 9, 10, 15, 11, 10`. Tìm số trung bình cộng, trung vị, tứ phân vị và mốt của mẫu số liệu trên.

<details markdown="1">
<summary>Đáp án</summary>

Sắp xếp tăng dần: `8, 9, 10, 10, 10, 11, 12, 14, 15` ($n = 9$).
- $\overline{x} = \dfrac{8 + 9 + 10 + 10 + 10 + 11 + 12 + 14 + 15}{9} = \dfrac{99}{9} = 11$ giờ.
- $M_e = Q_2 = 10$ (số thứ $5$).
- Nửa trái `8, 9, 10, 10` $\implies Q_1 = \dfrac{9 + 10}{2} = 9{,}5$.
- Nửa phải `11, 12, 14, 15` $\implies Q_3 = \dfrac{12 + 14}{2} = 13$.
- Mốt: $M_o = 10$ (xuất hiện $3$ lần).

</details>

### Bậc 2: Hiểu khái niệm

Một lớp học có $10$ học sinh tham gia khảo sát chiều cao. Khi tính toán, bạn thư kí ghi nhầm chiều cao của một bạn từ $160\text{ cm}$ thành $1\,600\text{ cm}$. Trong ba đại lượng: **số trung bình**, **trung vị** và **mốt**, đại lượng nào bị thay đổi mạnh, đại lượng nào hầu như không bị ảnh hưởng bởi lỗi ghi chép này?

<details markdown="1">
<summary>Đáp án</summary>

- **Số trung bình** bị thay đổi cực mạnh (tăng thêm $\dfrac{1\,600 - 160}{10} = 144\text{ cm}$!).
- **Trung vị** và **mốt** hầu như không bị ảnh hưởng (vì chỉ có một giá trị ở đầu trên bị đẩy ra xa, vị trí giữa và tần số các giá trị còn lại không đổi).

</details>

### Bậc 3: Phân tích và Chứng minh

Biết điểm trung bình của một nhóm gồm $4$ học sinh là $7{,}5$. Sau khi có thêm bạn thứ $5$ gia nhập nhóm, điểm trung bình của cả nhóm tăng lên thành $7{,}8$.
1. Tính điểm số của bạn thứ $5$.
2. Nếu bạn thứ $5$ đạt điểm $9{,}0$, có thể biết chắc chắn trung vị của nhóm $5$ bạn là bao nhiêu không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

1. Tổng điểm của $4$ bạn đầu là $4 \cdot 7{,}5 = 30$.
   Tổng điểm của $5$ bạn là $5 \cdot 7{,}8 = 39$.
   Vậy điểm của bạn thứ $5$ là $39 - 30 = 9{,}0$.
2. **Không thể biết chắc chắn trung vị**, vì ta mới chỉ biết tổng điểm của $4$ bạn đầu là $30$ chứ chưa biết điểm cụ thể của từng bạn (chẳng hạn bốn bạn đầu có thể là `7,5; 7,5; 7,5; 7,5` cho $M_e = 7{,}5$, hoặc `5; 8; 8,5; 8,5` cho $M_e = 8{,}5$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh $3$ số đặc trưng $\overline{x}$, $M_e$ và $M_o$ theo các tiêu chí: ưu điểm, hạn chế và tình huống ưu tiên sử dụng. Trong một cuộc khảo sát màu sắc điện thoại được yêu thích nhất (Đen, Trắng, Xanh, Vàng), số đặc trưng nào duy nhất có ý nghĩa?

<details markdown="1">
<summary>Đáp án</summary>

| Số đặc trưng | Ưu điểm | Hạn chế | Tình huống ưu tiên |
| :--- | :--- | :--- | :--- |
| Trung bình ($\overline{x}$) | Dùng toàn bộ dữ liệu | Nhạy cảm với ngoại lai | Dữ liệu cân đối, không có ngoại lai |
| Trung vị ($M_e$) | Bền vững trước ngoại lai | Bỏ qua độ lớn các giá trị đầu/cuối | Dữ liệu lệch (thu nhập, giá nhà) |
| Mốt ($M_o$) | Dùng được cho dữ liệu phi số | Có thể không duy nhất hoặc không có | Tìm thị hiếu, kích cỡ bán chạy nhất |

Trong khảo sát màu sắc điện thoại (dữ liệu định tính, không phải số), chỉ có **mốt ($M_o$)** là có ý nghĩa vì không thể cộng hay sắp xếp thứ tự tăng dần các màu sắc để tính $\overline{x}$ hay $M_e$.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta cộng thêm cùng một số $c$ vào **mọi** phần tử của một mẫu số liệu (ví dụ thưởng cho mỗi nhân viên thêm $2$ triệu đồng), thì $\overline{x}$, $M_e$, $Q_1, Q_3$ và $M_o$ thay đổi như thế nào?
2. Có thể tồn tại một mẫu số liệu gồm $5$ số nguyên dương khác nhau đôi một sao cho số trung bình $\overline{x} = 10$, trung vị $M_e = 10$, nhưng số lớn nhất đạt tới $25$ không? Hãy thử tìm một ví dụ như vậy!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm mốt và số trung bình của mẫu số liệu: `4, 6, 6, 7, 9, 10`.

<details markdown="1">
<summary>Đáp án</summary>

Mốt: $M_o = 6$ (xuất hiện $2$ lần, nhiều nhất).
Số trung bình: $\overline{x} = \dfrac{4 + 6 + 6 + 7 + 9 + 10}{6} = \dfrac{42}{6} = 7$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm tứ phân vị $Q_1, Q_2, Q_3$ của mẫu: `12, 5, 8, 15, 7, 10, 20, 6` ($n = 8$).

<details markdown="1">
<summary>Đáp án</summary>

Sắp xếp tăng dần: `5, 6, 7, 8, 10, 12, 15, 20`.
- $Q_2 = \dfrac{8 + 10}{2} = 9$.
- Nửa trái `5, 6, 7, 8` $\implies Q_1 = \dfrac{6 + 7}{2} = 6{,}5$.
- Nửa phải `10, 12, 15, 20` $\implies Q_3 = \dfrac{12 + 15}{2} = 13{,}5$.

</details>

**Bài tập 3 (Vận dụng).** Một cửa hàng giày bán được $5$ đôi cỡ $38$, $12$ đôi cỡ $39$, $9$ đôi cỡ $40$, $4$ đôi cỡ $41$. Chủ cửa hàng nên nhập cỡ giày nào nhiều nhất dựa trên số đặc trưng nào?

<details markdown="1">
<summary>Đáp án</summary>

Dựa vào **Mốt ($M_o = 39$)** vì cỡ $39$ có tần số bán cao nhất ($12$ đôi). (Trong trường hợp này, số trung bình có thể ra $39{,}4$ không phải một cỡ giày thực tế!)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phải sắp xếp mẫu theo thứ tự không giảm** trước khi tìm trung vị $M_e$ và tứ phân vị $Q_1, Q_2, Q_3$.
- Số trung bình $\overline{x}$ dùng mọi giá trị nhưng dễ bị lệch bởi ngoại lai; trung vị $M_e$ bền vững trước ngoại lai; mốt $M_o$ tìm giá trị phổ biến nhất (dùng được cho cả dữ liệu định tính).
</div>
