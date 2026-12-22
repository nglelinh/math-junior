---
layout: post
title: "Công thức cộng và công thức nhân xác suất"
chapter: '51'
order: 2
lang: vi
categories:
- chapter51
lesson_type: required
excerpt: "Quy tắc cộng xác suất cho hai biến cố bất kì hoặc xung khắc, quy tắc nhân cho hai biến cố độc lập và sơ đồ hình cây."
---

Khi biết xác suất thành công của từng thành phần, làm sao tính xác suất hệ thống gồm $2$ động cơ dự phòng hoạt động tốt (chỉ cần **ít nhất $1$** động cơ chạy), hay xác suất cả hai xạ thủ đều bắn trúng? Hai công thức chính — **công thức cộng** và **công thức nhân** — kết hợp cùng **sơ đồ hình cây** sẽ giải quyết gọn mọi bài toán này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng **công thức cộng xác suất** $P(A \cup B) = P(A) + P(B) - P(AB)$ (và $P(A) + P(B)$ khi $A, B$ xung khắc);
- áp dụng **công thức nhân xác suất** $P(AB) = P(A) \cdot P(B)$ khi $A, B$ độc lập;
- vẽ và đọc **sơ đồ hình cây** để giải các bài toán xác suất gồm nhiều bước độc lập hoặc nhiều nhánh xung khắc.

</div>

## Bài toán mở đầu

Trong một ngã tư có $3$ cụm đèn giao thông hoạt động độc lập nhau trên lộ trình từ nhà đến trường. Xác suất để bạn gặp đèn xanh tại cụm thứ nhất, thứ hai và thứ ba lần lượt là $0{,}6$; $0{,}7$ và $0{,}8$.

Bạn thắc mắc: *"Xác suất để đi một mạch cả $3$ ngã tư đều gặp đèn xanh có phải là lấy $0{,}6 + 0{,}7 + 0{,}8 = 2{,}1$ không?"* Tất nhiên xác suất không bao giờ vượt quá $1$!

**Câu hỏi:** Ta phải dùng phép tính nào (cộng hay nhân) để tính xác suất *"Cả $3$ đèn đều xanh"*, và dùng phép tính nào để tính xác suất *"Gặp ít nhất $1$ đèn xanh"* trên suốt quãng đường?

## Trực giác và Khám phá

Để phân biệt rạch ròi khi nào **cộng** và khi nào **nhân**, hãy nhớ quy tắc vàng của ngôn ngữ xác suất:
- **"VÀ" (cả hai đều xảy ra — biến cố giao $AB$):** Dùng **phép nhân** (khi độc lập). Vì đòi hỏi *nhiều điều kiện cùng lúc* nên cơ hội phải **thu hẹp lại**: $0{,}6 \cdot 0{,}7 \cdot 0{,}8 = 0{,}336$ (nhỏ hơn từng xác suất thành phần).
- **"HOẶC" (ít nhất một xảy ra — biến cố hợp $A \cup B$):** Dùng **phép cộng**, nhưng phải cẩn thận **trừ đi phần giao $P(AB)$** nếu hai biến cố không xung khắc (vì nếu cộng thẳng $P(A) + P(B)$ thì phần giao $AB$ bị cộng đếm đúp tới $2$ lần!).

Hãy kéo hai thanh trượt $P(A)$ và $P(B)$ trong sơ đồ cây tương tác dưới đây để quan sát xác suất trên từng nhánh (quy tắc nhân theo chiều ngang) và cách tính $P(A \cap B)$, $P(A \cup B)$ tự động cập nhật:

{% include interactive-frame.html path="interactives/chapter51/probability-tree.html" title="Minh hoạ: Sơ đồ cây xác suất" description="Thay đổi P(A) và P(B) để theo dõi quy tắc nhân và quy tắc cộng xác suất trên sơ đồ cây." height="450px" %}

Khi nhìn trên sơ đồ hình cây:
- Xác suất đi hết một nhánh nối tiếp từ gốc đến ngọn là **tích** các xác suất dọc theo nhánh đó.
- Xác suất của một biến cố gồm nhiều nhánh rời nhau (xung khắc) là **tổng** xác suất của các nhánh đó.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức cộng xác suất).**
- **Công thức cộng tổng quát:** Với hai biến cố $A$ và $B$ bất kì:
  $$P(A \cup B) = P(A) + P(B) - P(AB).$$
- **Trường hợp hai biến cố xung khắc** ($AB = \varnothing$):
  $$P(A \cup B) = P(A) + P(B).$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Công thức nhân xác suất cho các biến cố độc lập).**
- Nếu $A$ và $B$ là hai biến cố **độc lập** thì:
  $$P(AB) = P(A) \cdot P(B).$$
- **Mở rộng:** Nếu $A_1, A_2, \ldots, A_n$ độc lập đôi một và độc lập toàn phần thì:
  $$P(A_1 A_2 \cdots A_n) = P(A_1) \cdot P(A_2) \cdots P(A_n).$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Quên trừ $P(AB)$ trong công thức cộng:** Khi $A$ và $B$ không xung khắc (ví dụ: thích Toán và thích Văn, hoặc hai người cùng bắn trúng bia), tổng $P(A) + P(B)$ có thể vượt quá $1$ nếu quên trừ $P(AB)$.
2. **Dùng công thức nhân $P(AB) = P(A) \cdot P(B)$ khi $A, B$ không độc lập:** Công thức nhân ở lớp 11 chỉ đúng khi $A$ và $B$ **độc lập** (chẳng hạn tung hai đồng xu, rút có hoàn lại, hai thiết bị chạy độc lập).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hai xạ thủ bắn độc lập).** Hai người A và B bắn độc lập vào bia với xác suất trúng lần lượt là $0{,}7$ và $0{,}8$. Tính xác suất để:
a) Cả hai người đều bắn trúng;
b) Có ít nhất một người bắn trúng.

Gọi $A, B$ là biến cố người A, B bắn trúng ($A$ và $B$ độc lập).
- **a)** Dùng công thức nhân cho hai biến cố độc lập:
  $$P(AB) = P(A) \cdot P(B) = 0{,}7 \cdot 0{,}8 = 0{,}56.$$
- **b)** Dùng công thức cộng tổng quát:
  $$P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}7 + 0{,}8 - 0{,}56 = 0{,}94.$$
  *(Cách 2 — dùng biến cố đối "cả hai đều trượt": $\overline{A}\,\overline{B}$ có xác suất $0{,}3 \cdot 0{,}2 = 0{,}06$, suy ra $1 - 0{,}06 = 0{,}94$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải quyết Bài toán mở đầu — Chuỗi $3$ đèn giao thông độc lập).** Ba cụm đèn giao thông hoạt động độc lập có xác suất gặp đèn xanh lần lượt là $0{,}6$; $0{,}7$ và $0{,}8$. Tính xác suất để:
a) Cả $3$ cụm đèn đều xanh;
b) Gặp ít nhất $1$ đèn xanh trên lộ trình.

Gọi $X_1, X_2, X_3$ là biến cố gặp đèn xanh tại cụm $1, 2, 3$ ($X_1, X_2, X_3$ độc lập).
- **a)** Xác suất cả $3$ đèn đều xanh:
  $$P(X_1 X_2 X_3) = 0{,}6 \cdot 0{,}7 \cdot 0{,}8 = 0{,}336.$$
- **b)** Xét biến cố đối *"Không gặp đèn xanh nào"* (cả $3$ đèn đều không xanh):
  $$P(\overline{X_1}\,\overline{X_2}\,\overline{X_3}) = (1 - 0{,}6)(1 - 0{,}7)(1 - 0{,}8) = 0{,}4 \cdot 0{,}3 \cdot 0{,}2 = 0{,}024.$$
  Vậy xác suất gặp ít nhất $1$ đèn xanh là $1 - 0{,}024 = 0{,}976$ ($97{,}6\%$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kết hợp công thức nhân và công thức cộng cho các nhánh xung khắc).** Túi thứ nhất đựng $3$ bi đỏ và $2$ bi xanh; túi thứ hai đựng $4$ bi đỏ và $1$ bi xanh. Lấy ngẫu nhiên mỗi túi $1$ viên bi. Tính xác suất để $2$ viên bi lấy ra **cùng màu**.

Gọi $D_1, X_1$ là biến cố lấy được bi đỏ, xanh ở túi $1$; $D_2, X_2$ là biến cố lấy được bi đỏ, xanh ở túi $2$. Hai phép lấy ở hai túi là độc lập.
Biến cố $M$: *"Hai viên cùng màu"* gồm $2$ trường hợp xung khắc: $D_1 D_2$ (cùng đỏ) hoặc $X_1 X_2$ (cùng xanh).
- $P(D_1 D_2) = P(D_1) \cdot P(D_2) = \dfrac{3}{5} \cdot \dfrac{4}{5} = \dfrac{12}{25} = 0{,}48$.
- $P(X_1 X_2) = P(X_1) \cdot P(X_2) = \dfrac{2}{5} \cdot \dfrac{1}{5} = \dfrac{2}{25} = 0{,}08$.
- Áp dụng công thức cộng cho hai biến cố xung khắc:
  $$P(M) = P(D_1 D_2) + P(X_1 X_2) = \dfrac{12}{25} + \dfrac{2}{25} = \dfrac{14}{25} = 0{,}56.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm phần giao hoặc phần hợp từ bảng khảo sát).** Khảo sát $100$ học sinh khối 11 về sở thích thể thao: có $65$ bạn thích Bóng đá, $45$ bạn thích Cầu lông và $25$ bạn thích cả hai môn. Chọn ngẫu nhiên $1$ học sinh. Tính xác suất để học sinh đó:
a) Thích ít nhất một trong hai môn;
b) Chỉ thích Bóng đá mà không thích Cầu lông.

Gọi $A$: *"Thích Bóng đá"* ($P(A) = 0{,}65$), $B$: *"Thích Cầu lông"* ($P(B) = 0{,}45$), và $P(AB) = 0{,}25$.
- **a)** $P(A \cup B) = P(A) + P(B) - P(AB) = 0{,}65 + 0{,}45 - 0{,}25 = 0{,}85$.
- **b)** Số bạn thích Bóng đá được tách thành $2$ phần xung khắc: *chỉ thích Bóng đá* ($A\overline{B}$) và *thích cả hai* ($AB$). Do đó:
  $$P(A\overline{B}) = P(A) - P(AB) = 0{,}65 - 0{,}25 = 0{,}40.$$
</div>

## Ứng dụng

Công thức cộng và công thức nhân là nền tảng của kĩ thuật thiết kế độ tin cậy và mô hình rủi ro:
- **Thiết kế dự phòng (hàng không, máy chủ đám mây):** Nếu một bộ phận có tỉ lệ lỗi $5\%$, ghép $2$ bộ phận chạy độc lập song song sẽ kéo tỉ lệ hỏng đồng thời xuống chỉ còn $0{,}05^2 = 0{,}25\%$ — nâng độ an toàn lên $99{,}75\%$.
- **Đánh giá rủi ro chuỗi cung ứng:** Nếu một đơn hàng cần qua $3$ trạm trung chuyển độc lập với tỉ lệ đúng hạn mỗi trạm là $90\%$, xác suất giao đúng hạn toàn tuyến là $0{,}9^3 = 72{,}9\%$ (thấp hơn đáng kể so với mức $90\%$ của từng trạm).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa công thức cộng và nhân xác suất]({{ site.baseurl }}/public/images/chapter51/ex_51_02_prob_add_mul.svg)

**Bài 1.** Cho hai biến cố độc lập $A$ và $B$ với $P(A) = 0{,}6$ và $P(B) = 0{,}5$. Tính $P(AB)$ và $P(A \cup B)$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $A, B$ độc lập: $P(AB) = 0{,}6 \cdot 0{,}5 = 0{,}3$.
- Công thức cộng: $P(A \cup B) = 0{,}6 + 0{,}5 - 0{,}3 = 0{,}8$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Cho hai biến cố $A, B$ thỏa mãn $P(A) = 0{,}4$, $P(B) = 0{,}5$ và $P(A \cup B) = 0{,}9$. Hỏi $A$ và $B$ có xung khắc với nhau không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Từ $P(A \cup B) = P(A) + P(B) - P(AB)$, suy ra:
$$P(AB) = 0{,}4 + 0{,}5 - 0{,}9 = 0.$$
Vì $P(AB) = 0$ (nếu không gian mẫu hữu hạn đồng khả năng thì $AB = \varnothing$), ta kết luận $A$ và $B$ **xung khắc** (hoặc nói chính xác hơn trong lí thuyết tổng quát là $P(AB) = 0$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Hai bệnh nhân $X$ và $Y$ điều trị độc lập cùng một loại thuốc, với xác suất khỏi bệnh lần lượt là $0{,}8$ và $0{,}9$. Tính xác suất để **có đúng một người** khỏi bệnh.

<details markdown="1">
<summary>Đáp án</summary>

Biến cố *"Có đúng một người khỏi bệnh"* là hợp của hai biến cố xung khắc: $X\overline{Y}$ ("X khỏi, Y không khỏi") và $\overline{X}Y$ ("X không khỏi, Y khỏi").
- $P(X\overline{Y}) = 0{,}8 \cdot (1 - 0{,}9) = 0{,}8 \cdot 0{,}1 = 0{,}08$.
- $P(\overline{X}Y) = (1 - 0{,}8) \cdot 0{,}9 = 0{,}2 \cdot 0{,}9 = 0{,}18$.
Vậy xác suất cần tìm là $0{,}08 + 0{,}18 = 0{,}26$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Để bảo đảm một cuộc gọi trực tuyến thông suốt, kĩ sư chọn giữa hai cấu hình mạng có độ tin cậy từng thiết bị như sau:
- **Cấu hình 1:** Dùng $1$ bộ phát Wi-Fi cao cấp hoạt động ổn định với xác suất $0{,}95$.
- **Cấu hình 2:** Dùng $2$ bộ phát Wi-Fi phổ thông hoạt động độc lập song song, mỗi bộ ổn định với xác suất $0{,}8$ (chỉ cần ít nhất $1$ bộ chạy là mạng thông suốt).

Cấu hình nào cho xác suất kết nối thông suốt cao hơn?

<details markdown="1">
<summary>Đáp án</summary>

- **Cấu hình 1:** $P_1 = 0{,}95$.
- **Cấu hình 2:** Xác suất cả hai bộ cùng hỏng là $(1 - 0{,}8) \cdot (1 - 0{,}8) = 0{,}2 \cdot 0{,}2 = 0{,}04$.
  Suy ra xác suất ít nhất $1$ bộ chạy là $P_2 = 1 - 0{,}04 = 0{,}96$.

Vì $0{,}96 > 0{,}95$, **Cấu hình 2** (dự phòng song song bằng $2$ thiết bị phổ thông) lại đáng tin cậy hơn cả $1$ thiết bị cao cấp!

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Một hệ thống gồm $n$ linh kiện giống hệt nhau, mỗi linh kiện có xác suất hỏng là $p = 0{,}1$ và hoạt động độc lập. Nếu muốn xác suất hệ thống hoạt động tốt đạt ít nhất $99{,}9\%$ (tức xác suất hỏng toàn hệ thống không quá $0{,}001$), hệ thống cần mắc song song tối thiểu bao nhiêu linh kiện?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $P(A) = 0{,}4$, $P(B) = 0{,}5$ và $P(AB) = 0{,}2$. Tính $P(A \cup B)$.

<details>
<summary>Đáp án</summary>

$P(A \cup B) = 0{,}4 + 0{,}5 - 0{,}2 = 0{,}7$.

</details>

**Bài tập 2 (Thông hiểu).** Một máy bay có hai động cơ hoạt động độc lập, xác suất mỗi động cơ bị hỏng trong chuyến bay là $0{,}05$. Máy bay bay an toàn nếu có ít nhất một động cơ không hỏng. Tính xác suất máy bay bay an toàn.

<details>
<summary>Đáp án</summary>

Xác suất cả hai động cơ đều hỏng: $0{,}05 \cdot 0{,}05 = 0{,}0025$.
Xác suất bay an toàn (ít nhất 1 động cơ chạy): $1 - 0{,}0025 = 0{,}9975$ ($99{,}75\%$).

</details>

**Bài tập 3 (Vận dụng).** Trong một lớp học, $60\%$ học sinh thích Toán, $50\%$ thích Văn và $30\%$ thích cả hai môn. Chọn ngẫu nhiên $1$ học sinh. Tính xác suất để học sinh đó không thích cả Toán lẫn Văn.

<details>
<summary>Đáp án</summary>

Xác suất thích ít nhất một trong hai môn: $P(T \cup V) = 0{,}6 + 0{,}5 - 0{,}3 = 0{,}8$.
Xác suất không thích môn nào: $1 - 0{,}8 = 0{,}2$ ($20\%$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Công thức cộng tổng quát:** $P(A \cup B) = P(A) + P(B) - P(AB)$ (nếu $A, B$ xung khắc thì $P(A \cup B) = P(A) + P(B)$).
- **Công thức nhân độc lập:** Nếu $A, B$ độc lập thì $P(AB) = P(A) \cdot P(B)$.
- **Sơ đồ hình cây:** Nhân dọc theo các bước của một nhánh, cộng các nhánh rời nhau thuộc cùng biến cố.
</div>
