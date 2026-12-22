---
layout: post
title: "Xác suất của biến cố theo định nghĩa cổ điển"
chapter: '42'
order: 2
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Tính xác suất cổ điển bằng công thức tổ hợp, quy tắc tính xác suất biến cố đối P(Ā) = 1 - P(A) và liên hệ khoá Xác suất Thống kê."
---

Kết hợp công thức xác suất cổ điển $P(A) = \dfrac{n(A)}{n(\Omega)}$ với các công cụ đếm $P_n, A_n^k, C_n^k$, ta có thể tính chính xác xác suất của những bài toán phức tạp: rút ngẫu nhiên nhiều thẻ, chọn ban chấp hành, hay kiểm tra chất lượng sản phẩm trong dây chuyền sản xuất.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- vận dụng quy tắc đếm, hoán vị, chỉnh hợp và tổ hợp để tính xác suất cổ điển $P(A) = \dfrac{n(A)}{n(\Omega)}$;
- sử dụng thành thạo công thức **xác suất biến cố đối** $P(\overline{A}) = 1 - P(A)$;
- nắm vững các tính chất cơ bản của xác suất ($0 \le P(A) \le 1$, $P(\varnothing) = 0$, $P(\Omega) = 1$) và liên hệ với thực tiễn kiểm định, chọn mẫu.

</div>

## Bài toán mở đầu

Trong một phân xưởng, lô hàng gồm $20$ sản phẩm vừa xuất xưởng có lẫn $3$ phế phẩm. Trước khi đóng gói giao cho khách, nhân viên kiểm tra chất lượng (QC) lấy ngẫu nhiên đồng thời $4$ sản phẩm để kiểm tra. Lô hàng chỉ được thông qua nếu trong $4$ sản phẩm lấy ra có **không quá $1$ phế phẩm**.

**Câu hỏi:** Với quy trình lấy mẫu ngẫu nhiên này, xác suất để lô hàng vượt qua khâu kiểm tra là bao nhiêu? Làm thế nào tính tỉ số giữa số cách chọn đạt chuẩn và tổng số cách chọn trong hàng nghìn tổ hợp có thể?

## Trực giác và Khám phá

Dù số kết quả của một phép thử lên đến hàng nghìn hay hàng triệu ($C_{20}^4 = 4\,845$), nguyên lí chính của **xác suất cổ điển** vẫn giữ nguyên: nếu mọi phần tử trong $\Omega$ đều **đồng khả năng**, xác suất của biến cố $A$ chính là tỉ lệ phần trăm số kết quả nằm trong $A$ trên toàn bộ $\Omega$:
$$P(A) = \dfrac{n(A)}{n(\Omega)}.$$

Để cảm nhận rõ sự phân bố xác suất trên một không gian mẫu hoàn chỉnh, hãy thử tương tác với mô hình $36$ ô khi gieo $2$ con xúc xắc cân đối bên dưới. Kéo thanh chọn tổng $k$ để quan sát số kết quả thuận lợi $n(A)$ và tỉ số $P(A) = \dfrac{n(A)}{36}$ thay đổi ra sao:

{% include interactive-frame.html path="interactives/chapter42/classical-prob.html" title="Minh hoạ: Không gian mẫu 2 xúc xắc (36 ô)" description="Kéo tổng k để đếm ngay số kết quả thuận lợi n(A) và xác suất P(A) = n(A)/36." height="450px" %}

Khi bài toán chuyển từ $36$ ô sang hàng nghìn tổ hợp như lô hàng $20$ sản phẩm trên, ta có một "vũ khí" đắc lực là **xác suất biến cố đối**:
$$P(A) + P(\overline{A}) = \dfrac{n(A)}{n(\Omega)} + \dfrac{n(\overline{A})}{n(\Omega)} = \dfrac{n(\Omega)}{n(\Omega)} = 1 \implies P(A) = 1 - P(\overline{A}).$$
Nhờ công thức này, nếu tính trực tiếp $P(A)$ phải cộng nhiều trường hợp rời nhau, ta chỉ việc tính $P(\overline{A})$ rồi lấy $1$ trừ đi!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định nghĩa 1 và Định lí 1 (Xác suất cổ điển và tính chất).** Giả sử phép thử có không gian mẫu $\Omega$ gồm hữu hạn các kết quả **đồng khả năng**. Khi đó:
1. **Công thức xác suất cổ điển:** Với mọi biến cố $A \subset \Omega$:
   $$P(A) = \dfrac{n(A)}{n(\Omega)}.$$
2. **Các tính chất cơ bản:**
   - $P(\varnothing) = 0$, $\quad P(\Omega) = 1$.
   - $0 \le P(A) \le 1$ với mọi biến cố $A$.
3. **Công thức xác suất biến cố đối:**
   $$P(\overline{A}) = 1 - P(A).$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Tử số dùng chỉnh hợp $A$, mẫu số lại dùng tổ hợp $C$ (hoặc ngược lại):** Quy ước đếm (có thứ tự hay không có thứ tự) phải **nhất quán tuyệt đối** ở cả tử số $n(A)$ và mẫu số $n(\Omega)$. Nếu mẫu số chọn đồng thời không xét thứ tự ($C_n^k$), thì tử số cũng phải đếm không xét thứ tự.
2. **Chia xác suất bằng số thập phân làm tròn quá sớm:** Trong các bài toán tổ hợp, nên rút gọn phân số tối giản trước, chỉ đổi sang số thập phân ở bước cuối cùng nếu đề bài yêu cầu.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Áp dụng xác suất biến cố đối).** Một hộp có $5$ viên bi đỏ và $7$ viên bi xanh. Lấy ngẫu nhiên đồng thời $3$ viên bi. Tính xác suất để lấy được ít nhất $1$ viên bi đỏ.

- Tổng số bi là $5 + 7 = 12 \implies n(\Omega) = C_{12}^3 = 220$.
- Gọi $A$: *"Lấy được ít nhất $1$ bi đỏ"* $\implies \overline{A}$: *"Cả $3$ viên đều màu xanh"*.
- Ta có $n(\overline{A}) = C_7^3 = 35 \implies P(\overline{A}) = \dfrac{35}{220} = \dfrac{7}{44}$.
- Suy ra:
  $$P(A) = 1 - P(\overline{A}) = 1 - \dfrac{7}{44} = \dfrac{37}{44}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải quyết Bài toán mở đầu — Kiểm tra chất lượng lô hàng).** Một lô hàng gồm $20$ sản phẩm trong đó có $3$ phế phẩm và $17$ sản phẩm đạt chuẩn. Lấy ngẫu nhiên đồng thời $4$ sản phẩm. Tính xác suất để trong $4$ sản phẩm lấy ra có không quá $1$ phế phẩm.

- Số cách lấy ngẫu nhiên đồng thời $4$ sản phẩm từ $20$ sản phẩm là:
  $$n(\Omega) = C_{20}^4 = 4\,845.$$
- Gọi $B$ là biến cố *"Có không quá $1$ phế phẩm"* (tức $0$ phế phẩm hoặc $1$ phế phẩm):
  - Trường hợp $0$ phế phẩm (cả $4$ đều đạt chuẩn): $C_{17}^4 = 2\,380$ cách.
  - Trường hợp $1$ phế phẩm và $3$ sản phẩm đạt chuẩn: $C_3^1 \cdot C_{17}^3 = 3 \cdot 680 = 2\,040$ cách.
  Suy ra $n(B) = 2\,380 + 2\,040 = 4\,420$.
- Xác suất để lô hàng vượt qua khâu kiểm tra là:
  $$P(B) = \dfrac{4\,420}{4\,845} = \dfrac{52}{57} \approx 0{,}9123 \text{ (hay } 91{,}23\%\text{)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hoán vị và xếp khối liền nhau).** Xếp ngẫu nhiên $3$ quyển sách Toán khác nhau, $2$ quyển sách Vật lí khác nhau và $1$ quyển sách Hóa học thành một hàng ngang trên kệ. Tính xác suất để $3$ quyển sách Toán được xếp đứng cạnh nhau.

- Tổng số cách xếp $6$ quyển sách khác nhau lên kệ là $n(\Omega) = 6! = 720$.
- Coi $3$ quyển sách Toán đứng cạnh nhau là một "khối" duy nhất; trong khối đó có $3!$ cách hoán vị vị trí giữa $3$ quyển Toán.
- Xếp khối sách Toán cùng $2$ quyển Vật lí và $1$ quyển Hóa học (tổng cộng $4$ đối tượng) có $4!$ cách.
- Suy ra số kết quả thuận lợi là $n(C) = 4! \cdot 3! = 24 \cdot 6 = 144$.
- Xác suất cần tìm:
  $$P(C) = \dfrac{144}{720} = \dfrac{1}{5} = 0{,}2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Nghịch lí ngày sinh cho nhóm nhỏ).** Một nhóm bạn gồm $4$ người gặp nhau ngẫu nhiên. Giả sử một năm có $365$ ngày và ngày sinh của mỗi người phân bố đều, độc lập qua các ngày trong năm. Tính xác suất để **có ít nhất $2$ người trong nhóm trùng ngày sinh nhật** (làm tròn đến hàng phần nghìn).

- Mỗi người có $365$ khả năng ngày sinh, nên theo quy tắc nhân:
  $$n(\Omega) = 365^4.$$
- Gọi $D$: *"Có ít nhất $2$ người trùng ngày sinh"* $\implies \overline{D}$: *"Cả $4$ người có ngày sinh đôi một khác nhau"*.
- Số kết quả thuận lợi cho $\overline{D}$ là $n(\overline{D}) = A_{365}^4 = 365 \cdot 364 \cdot 363 \cdot 362$.
- Suy ra:
  $$P(D) = 1 - \dfrac{365 \cdot 364 \cdot 363 \cdot 362}{365^4} \approx 1 - 0{,}9836 = 0{,}0164 \text{ (khoảng } 1{,}6\%\text{)}.$$
</div>

## Ứng dụng

Xác suất cổ điển kết hợp tổ hợp là công cụ tính toán chính của nhiều bài toán thực tiễn:
- **Thống kê kiểm định chất lượng (AQL):** Trong sản xuất công nghiệp, thay vì kiểm tra toàn bộ $100\%$ sản phẩm (tốn kém hoặc phá hủy mẫu), người ta tính toán cỡ mẫu $k$ sao cho xác suất phát hiện lô hàng lỗi vượt ngưỡng cho phép đạt mức tin cậy cao (ví dụ $95\%$).
- **Phân tích trò chơi và bảo hiểm rủi ro:** Từ xác suất trúng thưởng xổ số kiến thiết ($\dfrac{1}{10^6}$ đối với giải đặc biệt $6$ chữ số) đến việc thiết kế tỉ lệ phần thưởng cân bằng trong trò chơi trực tuyến.
- **Chuẩn bị cho Toán lớp 11 và bậc Đại học:** Công thức $P(A) = \dfrac{n(A)}{n(\Omega)}$ là cơ sở trực tiếp cho quy tắc cộng, quy tắc nhân xác suất, xác suất có điều kiện và phân phối nhị thức ở lớp 11–12 cũng như khoá **Xác suất và Thống kê**.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bài toán xác suất cổ điển rút bi trong hộp]({{ site.baseurl }}/public/images/chapter42/ex_42_02_classical_prob.svg)

**Bài 1.** Một hộp có $5$ viên bi đỏ và $4$ viên bi xanh cùng kích thước. Lấy ngẫu nhiên đồng thời $3$ viên bi. Tính xác suất để cả $3$ viên bi lấy ra có **cùng màu**.

<details markdown="1">
<summary>Đáp án</summary>

Số phần tử không gian mẫu: $n(\Omega) = C_9^3 = 84$.
Gọi $A$: *"Cả $3$ viên cùng màu"* (cùng đỏ hoặc cùng xanh):
$$n(A) = C_5^3 + C_4^3 = 10 + 4 = 14.$$
Xác suất: $P(A) = \dfrac{14}{84} = \dfrac{1}{6}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Cho biến cố $A$ thỏa mãn $P(A) = 0{,}35$. Tính $P(\overline{A})$ và cho biết biến cố $A$ hay biến cố $\overline{A}$ có khả năng xảy ra cao hơn.

<details markdown="1">
<summary>Đáp án</summary>

$P(\overline{A}) = 1 - P(A) = 1 - 0{,}35 = 0{,}65$.
Vì $0{,}65 > 0{,}35$, biến cố $\overline{A}$ có khả năng xảy ra cao hơn.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Từ các chữ số $\{1; 2; 3; 4; 5\}$, lập ngẫu nhiên một số tự nhiên có $3$ chữ số đôi một khác nhau. Tính xác suất để số lập được là một số chẵn.

<details markdown="1">
<summary>Đáp án</summary>

- Không gian mẫu: $n(\Omega) = A_5^3 = 5 \cdot 4 \cdot 3 = 60$.
- Để số lập được là số chẵn, chữ số hàng đơn vị có $2$ cách chọn (từ $\{2; 4\}$); hai chữ số đầu chọn từ $4$ chữ số còn lại có $A_4^2 = 12$ cách.
  Suy ra $n(A) = 2 \cdot 12 = 24$.
- Xác suất: $P(A) = \dfrac{24}{60} = \dfrac{2}{5} = 0{,}4$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Một túi có $5$ viên bi trắng và $5$ viên bi đen cùng kích thước. Xét hai phép thử:
- **Phép thử 1:** Lấy ngẫu nhiên đồng thời $2$ viên bi (tức lấy không hoàn lại).
- **Phép thử 2:** Lấy ngẫu nhiên $1$ viên bi, ghi lại màu rồi **trả lại vào túi**, sau đó lấy tiếp $1$ viên bi nữa (lấy có hoàn lại).

Ở phép thử nào thì xác suất để *"hai viên bi lấy ra khác màu"* lớn hơn? Tính cụ thể để so sánh.

<details markdown="1">
<summary>Đáp án</summary>

- Ở **Phép thử 1** (lấy đồng thời không hoàn lại): $n(\Omega_1) = C_{10}^2 = 45$, số cặp khác màu ($1$ trắng, $1$ đen) là $5 \cdot 5 = 25$.
  Suy ra $P_1 = \dfrac{25}{45} = \dfrac{5}{9} \approx 0{,}556$.
- Ở **Phép thử 2** (có hoàn lại): $n(\Omega_2) = 10 \cdot 10 = 100$. Các cặp có thứ tự khác màu gồm (Trắng, Đen) hoặc (Đen, Trắng), có $5 \cdot 5 + 5 \cdot 5 = 50$ kết quả.
  Suy ra $P_2 = \dfrac{50}{100} = \dfrac{1}{2} = 0{,}5$.

Vậy **Phép thử 1** cho xác suất lấy được $2$ bi khác màu lớn hơn ($\dfrac{5}{9} > \dfrac{1}{2}$), vì khi đã lấy ra $1$ viên màu này mà không trả lại thì tỉ lệ viên màu kia còn lại trong túi tăng lên ($\dfrac{5}{9} > \dfrac{5}{10}$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Trong Ví dụ 4 (bài toán ngày sinh nhật), với $4$ người thì xác suất có ít nhất $2$ người trùng sinh nhật chỉ là $1{,}6\%$. Theo em, một lớp học cần có khoảng bao nhiêu học sinh để xác suất có ít nhất $2$ bạn trùng ngày sinh nhật vượt quá $50\%$? Hãy thử giải thích vì sao con số thực tế ($23$ người) lại nhỏ hơn nhiều so với trực giác thông thường của nhiều người!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Từ một hộp gồm $4$ bi trắng và $6$ bi đen, lấy ngẫu nhiên đồng thời $2$ bi. Tính xác suất để cả $2$ bi đều màu trắng.

<details>
<summary>Đáp án</summary>

$n(\Omega) = C_{10}^2 = 45$; $n(A) = C_4^2 = 6 \implies P(A) = \dfrac{6}{45} = \dfrac{2}{15}$.

</details>

**Bài tập 2 (Thông hiểu).** Xếp ngẫu nhiên $4$ bạn nam và $2$ bạn nữ thành một hàng dọc. Tính xác suất để $2$ bạn nữ đứng cạnh nhau.

<details>
<summary>Đáp án</summary>

$n(\Omega) = 6! = 720$.
Coi $2$ bạn nữ là $1$ "khối" (có $2!$ cách hoán vị nội bộ), xếp khối này cùng $4$ bạn nam có $5!$ cách.
Vậy $n(A) = 5! \cdot 2! = 240 \implies P(A) = \dfrac{240}{720} = \dfrac{1}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên $3$ đỉnh từ $8$ đỉnh của một bát giác đều. Tính xác suất để $3$ đỉnh được chọn tạo thành một tam giác vuông.

<details markdown="1">
<summary>Đáp án</summary>

$n(\Omega) = C_8^3 = 56$.
Bát giác đều nội tiếp đường tròn có $4$ đường kính đi qua $8$ đỉnh. Để tạo thành tam giác vuông, ta chọn $1$ đường kính (trong $4$ đường kính) làm cạnh huyền, rồi chọn $1$ trong $6$ đỉnh còn lại làm đỉnh góc vuông: $n(A) = 4 \cdot 6 = 24$.
Xác suất: $P(A) = \dfrac{24}{56} = \dfrac{3}{7}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Xác suất cổ điển:** $P(A) = \dfrac{n(A)}{n(\Omega)}$ (với $0 \le P(A) \le 1$, $P(\varnothing) = 0$, $P(\Omega) = 1$).
- **Xác suất biến cố đối:** $P(\overline{A}) = 1 - P(A)$.
- **Nguyên tắc nhất quán:** Cách đếm (tổ hợp $C_n^k$ hay chỉnh hợp $A_n^k$) ở tử số $n(A)$ và mẫu số $n(\Omega)$ phải đồng nhất.
</div>
