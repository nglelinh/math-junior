---
layout: post
title: "Hai mặt phẳng song song và định lí Thalès trong không gian"
chapter: '48'
order: 4
lang: vi
categories:
- chapter48
lesson_type: required
excerpt: "Điều kiện hai mặt phẳng song song, tính chất giao tuyến song song, định lí Thalès trong không gian, hình lăng trụ và hình hộp."
---

Sàn nhà và trần nhà là hai mặt phẳng song song nhau: chúng không có bất kì điểm chung nào. Nếu một bức tường phẳng thứ ba cắt cả sàn nhà và trần nhà, hai đường mép tường (hai giao tuyến) chắc chắn song song với nhau. Đó chính là tính chất nền tảng của **hai mặt phẳng song song**, **định lí Thalès trong không gian**, đồng thời mở đường cho hai khối hình quen thuộc: **hình lăng trụ** và **hình hộp**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa và dấu hiệu chứng minh **hai mặt phẳng song song** (chứa hai đường thẳng cắt nhau cùng song song với mặt phẳng kia);
- tìm giao tuyến song song khi một mặt phẳng thứ ba cắt hai mặt phẳng song song;
- vận dụng **định lí Thalès trong không gian** để tính tỉ số và độ dài đoạn thẳng;
- nhận biết **hình lăng trụ**, **hình hộp** và tính chất các mặt, cạnh của chúng.

</div>

## Bài toán mở đầu

Một chiếc tủ sách nhiều tầng có các mặt kệ song song nhau, cắt hai thanh trụ đứng bên trái và bên phải (hơi nghiêng tạo thành hai cát tuyến) thành các đoạn thẳng tương ứng. Khi đo bên thanh trụ trái thấy khoảng cách từ tầng $1$ lên tầng $2$ là $6\text{ cm}$ (trên mô hình), từ tầng $2$ lên tầng $3$ là $9\text{ cm}$, còn tổng chiều cao đoạn nghiêng bên thanh trụ phải từ tầng $1$ đến tầng $3$ là $20\text{ cm}$.

Không cần đo trực tiếp từng tầng bên thanh trụ phải, làm sao ta tính ngay được độ dài từng đoạn trên thanh trụ phải?

**Câu hỏi:** Điều kiện nào bảo đảm hai mặt phẳng song song với nhau, và ba mặt phẳng song song tạo ra quy luật tỉ lệ gì trên hai đường thẳng cắt qua chúng?

## Trực giác và Khám phá

Tại sao để chứng minh hai mặt phẳng $(P)$ và $(Q)$ song song với nhau, ta lại cần tới **hai đường thẳng cắt nhau** trong $(P)$ cùng song song với $(Q)$, chứ không thể chỉ dùng *một* đường thẳng?

Hãy thử một thí nghiệm nhỏ với cuốn vở mở: đặt gáy vở (một đường thẳng $a$) song song với mặt bàn $(Q)$. Bạn vẫn có thể xoay trang bìa $(P)$ quanh gáy vở $a$ khiến trang bìa chúi xuống cắt mặt bàn! Chỉ khi bạn giữ thêm một đường thẳng thứ hai $b$ cắt $a$ (tạo thành một góc khung cứng chữ X trên trang bìa) cùng song song với mặt bàn, trang bìa $(P)$ mới bị khoá chặt hoàn toàn song song với $(Q)$!

Khi đã có hai mặt phẳng song song $(P) \parallel (Q)$, mọi mặt phẳng $(R)$ cắt cả hai mặt phẳng này sẽ để lại hai vết cắt không thể chạm nhau (vì nếu hai vết cắt chạm nhau thì $(P)$ và $(Q)$ sẽ có điểm chung!). Mà hai vết cắt lại cùng nằm trong $(R)$ nên chúng bắt buộc **song song với nhau**. Chính các cặp giao tuyến song song này biến bài toán ba mặt phẳng song song cắt hai cát tuyến thành hình thang / tam giác đồng dạng theo **định lí Thalès** quen thuộc!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hai mặt phẳng song song).** Hai mặt phẳng $(P)$ và $(Q)$ gọi là **song song với nhau** (kí hiệu $(P) \parallel (Q)$) nếu chúng không có điểm chung nào.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter48/48_04_hai_mat_phang_song_song.svg' | relative_url }}" alt="Hai mặt phẳng song song P và Q" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu hai mặt phẳng song song).** Nếu mặt phẳng $(P)$ chứa **hai đường thẳng cắt nhau** $a, b$ và cả $a, b$ đều song song với mặt phẳng $(Q)$ thì $(P) \parallel (Q)$:

$$\begin{cases} a, b \subset (P), \; a \cap b = \{I\} \\ a \parallel (Q), \; b \parallel (Q) \end{cases} \implies (P) \parallel (Q).$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Giao tuyến song song & Định lí Thalès trong không gian).**

1. **Giao tuyến song song:** Cho $(P) \parallel (Q)$. Nếu mặt phẳng $(R)$ cắt $(P)$ và $(Q)$ lần lượt theo hai giao tuyến $a$ và $b$ thì **$a \parallel b$**.
2. **Định lí Thalès trong không gian:** Ba mặt phẳng đôi một song song chắn trên hai cát tuyến bất kì những đoạn thẳng tương ứng tỉ lệ:
   $$\frac{AB}{A'B'} = \frac{BC}{B'C'} = \frac{AC}{A'C'}.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hình lăng trụ và Hình hộp).**

- **Hình lăng trụ:** Là hình gồm hai đáy là hai đa giác bằng nhau nằm trên hai mặt phẳng song song và các mặt bên là các hình bình hành (các cạnh bên song song và bằng nhau).
- **Hình hộp:** Là hình lăng trụ có đáy là hình bình hành (có $6$ mặt đều là hình bình hành, các cặp mặt đối song song và bằng nhau).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai rất hay gặp khi chứng minh $(P) \parallel (Q)$!**

Nếu hai đường thẳng $a, b$ nằm trong $(P)$ cùng song song với $(Q)$ nhưng **$a$ và $b$ lại song song với nhau** (không cắt nhau), ta **không thể** suy ra $(P) \parallel (Q)$! Phải kiểm tra rõ điều kiện **$a$ và $b$ cắt nhau** trong $(P)$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chứng minh hai mặt phẳng song song).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành tâm $O$. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SD$. Chứng minh $(OMN) \parallel (SBC)$.

**Lời giải.**
- Trong $\triangle SAC$: $O$ là trung điểm $AC$, $M$ là trung điểm $SA$, nên $OM$ là đường trung bình $\implies OM \parallel SC$. Vì $OM \not\subset (SBC)$ và $SC \subset (SBC)$ nên $OM \parallel (SBC)$.
- Trong $\triangle SAD$: $MN$ là đường trung bình $\implies MN \parallel AD \parallel BC$. Vì $MN \not\subset (SBC)$ và $BC \subset (SBC)$ nên $MN \parallel (SBC)$.
- Trong $(OMN)$, hai đường thẳng $OM$ và $MN$ **cắt nhau tại $M$** và cùng song song với $(SBC)$.
- Vậy $(OMN) \parallel (SBC)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Áp dụng định lí Thalès trong không gian — Bài toán mở đầu).** Ba mặt phẳng đôi một song song $(P) \parallel (Q) \parallel (R)$ chắn trên cát tuyến $d_1$ ba điểm $A, B, C$ và trên cát tuyến $d_2$ ba điểm $A', B', C'$. Biết $AB = 6\text{ cm}$, $BC = 9\text{ cm}$ và $A'C' = 20\text{ cm}$. Tính độ dài $A'B'$ và $B'C'$.

**Lời giải.**
- Áp dụng định lí Thalès trong không gian cho ba mặt phẳng song song $(P) \parallel (Q) \parallel (R)$:
  $$\frac{A'B'}{AB} = \frac{B'C'}{BC} = \frac{A'C'}{AC}.$$
- Ta có $AC = AB + BC = 6 + 9 = 15\text{ cm}$, nên tỉ số tương ứng là:
  $$\frac{A'C'}{AC} = \frac{20}{15} = \frac{4}{3}.$$
- Suy ra:
  $$A'B' = 6 \cdot \frac{4}{3} = 8\text{ cm}, \qquad B'C' = 9 \cdot \frac{4}{3} = 12\text{ cm}.$$
  *(Kiểm tra: $8 + 12 = 20\text{ cm}$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm thiết diện song song với một mặt phẳng).** Cho hình hộp $ABCD.A'B'C'D'$. Gọi $M$ là trung điểm của cạnh $AB$. Xác định thiết diện của hình hộp cắt bởi mặt phẳng $(P)$ đi qua $M$ và song song với mặt phẳng $(BDC')$.

**Lời giải.**
- Vì $(P) \parallel (BDC')$ nên khi cắt các mặt của hình hộp, giao tuyến của $(P)$ phải song song với giao tuyến của $(BDC')$ trên các mặt tương ứng (hoặc song song nhau trên hai mặt đối diện):
  - Trong mặt đáy $(ABCD)$ chứa $M$: $(P) \cap (ABCD)$ là đường thẳng qua $M$ song song với $BD$, cắt $AD$ tại $N$ ($N$ là trung điểm $AD$).
  - Trong mặt bên $(ABB'A')$ chứa $M$? Để dễ hơn, dùng hai mặt đối song song hoặc mặt $(ADD'A')$? Ta biết $(BDC')$ cắt $(BCC'B')$ theo $BC'$ và cắt $(DCC'D')$ theo $DC'$.
  - Vì $(ABB'A') \parallel (DCC'D')$, nên $(BDC')$ cắt $(ABB'A')$ theo đường thẳng qua $B$ song song với $DC'$ (tức là $BA'$!). Do đó $(P) \cap (ABB'A')$ là đường thẳng qua $M$ song song với $BA'$, cắt $AA'$ tại $P'$ ($P'$ là trung điểm $AA'$).
  - Trong mặt bên $(ADD'A')$, nối $N$ với $P'$ ta được đoạn giao tuyến $NP'$ (kiểm tra: $NP' \parallel AD' \parallel BC'$).
- Vì $M, N, P'$ lần lượt là trung điểm của $AB, AD, AA'$, ba đoạn thẳng $MN, NP', P'M$ khép kín thành **tam giác $MNP'$**.
- Vậy thiết diện cần tìm là tam giác $MNP'$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chứng minh đường thẳng song song mặt phẳng qua hai mặt phẳng song song).** Cho hình chóp $S.ABCD$ đáy là hình bình hành tâm $O$. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $CD$. Chứng minh $MN \parallel (SBC)$.

**Lời giải.**
- Gọi $E$ là trung điểm của $AB$. Khi đó $EN$ nối hai trung điểm $E, N$ của $AB, CD$ trong hình bình hành $ABCD$ nên $EN \parallel AD \parallel BC \implies EN \parallel (SBC)$.
- Trong $\triangle SAB$, $ME$ là đường trung bình nên $ME \parallel SB \implies ME \parallel (SBC)$.
- Trong mặt phẳng $(MNE)$, hai đường thẳng $ME$ và $EN$ cắt nhau tại $E$ và cùng song song với $(SBC)$, suy ra $(MNE) \parallel (SBC)$.
- Vì $MN \subset (MNE)$ và $(MNE) \parallel (SBC)$ nên **$MN \parallel (SBC)$**.
</div>

## Ứng dụng

- **Xây dựng nhà cao tầng và dầm cầu:** Các tầng sàn trong một toà nhà là hệ thống các mặt phẳng song song nhau; cầu thang bộ hay cột chống nghiêng đóng vai trò là cát tuyến cắt qua các mặt sàn, tuân theo đúng định lí Thalès trong không gian để chia đều bậc thang.
- **Đóng gói và kiến trúc khối (Hình lăng trụ, Hình hộp):** Hầu hết hộp đựng hàng hoá, container vận chuyển và phòng ở đều có dạng hình hộp chữ nhật (trường hợp đặc biệt của hình hộp) vì các cặp mặt đối song song giúp xếp chồng khít lên nhau không chừa khoảng trống.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa lăng trụ lục giác và kiểm tra công thức Euler]({{ site.baseurl }}/public/images/chapter48/ex_48_04_hex_prism_euler.svg)

Một hình lăng trụ lục giác (hai đáy là lục giác) có bao nhiêu mặt, bao nhiêu cạnh và bao nhiêu đỉnh? Kiểm tra xem công thức Euler $V - E + F = 2$ (với $V$ là số đỉnh, $E$ là số cạnh, $F$ là số mặt) có đúng cho hình lăng trụ này không.

<details markdown="1">
<summary>Đáp án</summary>

- **Số mặt ($F$):** $2$ đáy lục giác + $6$ mặt bên = **$8$ mặt**.
- **Số cạnh ($E$):** $6$ cạnh đáy trên + $6$ cạnh đáy dưới + $6$ cạnh bên = **$18$ cạnh**.
- **Số đỉnh ($V$):** $6$ đỉnh đáy trên + $6$ đỉnh đáy dưới = **$12$ đỉnh**.
- Kiểm tra công thức Euler: $V - E + F = 12 - 18 + 8 = 2$ (chính xác!).

</details>

### Bậc 2: Hiểu khái niệm

Cho hai mặt phẳng song song $(P) \parallel (Q)$. Khẳng định nào sau đây **sai**? Giải thích.
1. Mọi đường thẳng nằm trong $(P)$ đều song song với $(Q)$.
2. Nếu đường thẳng $a \subset (P)$ và đường thẳng $b \subset (Q)$ thì $a \parallel b$.

<details markdown="1">
<summary>Đáp án</summary>

- **Khẳng định 1 đúng:** Vì $(P)$ và $(Q)$ không có điểm chung nên bất kì đường thẳng nào nằm trong $(P)$ cũng không có điểm chung với $(Q)$, tức song song với $(Q)$.
- **Khẳng định 2 sai:** Đường thẳng $a \subset (P)$ và $b \subset (Q)$ không có điểm chung, nhưng chúng có thể **chéo nhau** (không đồng phẳng), chứ không bắt buộc song song.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa chứng minh hai mặt phẳng (BDA') và (B'D'C) song song]({{ site.baseurl }}/public/images/chapter48/ex_48_04_parallel_planes_box.svg)

Cho hình hộp $ABCD.A'B'C'D'$. Chứng minh rằng hai mặt phẳng $(BDA')$ và $(B'D'C)$ song song với nhau.

<details markdown="1">
<summary>Đáp án</summary>

- Tứ giác $BDD'B'$ có $BB' \parallel DD'$ và $BB' = DD'$ nên là hình bình hành $\implies BD \parallel B'D'$. Suy ra $BD \parallel (B'D'C)$.
- Tứ giác $A'BCD'$ có $A'B' \parallel CD$ và $A'B' = CD$? Xét $A'D' \parallel BC$ và $A'D' = BC$, nên $A'BCD'$ là hình bình hành $\implies A'B \parallel D'C$. Suy ra $A'B \parallel (B'D'C)$.
- Trong mặt phẳng $(BDA')$, hai đường thẳng $BD$ và $A'B$ cắt nhau tại $B$ và cùng song song với $(B'D'C)$.
- Vậy $(BDA') \parallel (B'D'C)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Để chứng minh một đường thẳng $d$ song song với mặt phẳng $(P)$, ta thường có hai chiến lược:
- **Chiến lược A:** Tìm trực tiếp $d' \subset (P)$ sao cho $d \parallel d'$.
- **Chiến lược B:** Dựng một mặt phẳng $(\alpha)$ chứa $d$ và chứng minh $(\alpha) \parallel (P)$.

Khi nào Chiến lược B (như trong Ví dụ 4) lại dễ hơn Chiến lược A?

<details markdown="1">
<summary>Đáp án</summary>

Chiến lược B dễ hơn hẳn khi ta **chưa thấy ngay đường thẳng $d'$ cụ thể nào trong $(P)$ song song với $d$** (ví dụ $MN$ nối hai trung điểm nằm lơ lửng giữa hai mặt chéo nhau của hình chóp), nhưng quanh $d$ lại dễ dựng một tam giác hoặc mặt phẳng $(\alpha)$ có $2$ cạnh song song sẵn với $2$ cạnh của $(P)$.

</details>

### Bậc 5: Khám phá mở rộng

Cho hình hộp $ABCD.A'B'C'D'$. Ở Bậc 3 ta đã biết $(BDA') \parallel (B'D'C)$. Nếu nối đường chéo lớn $AC'$ của hình hộp, đường chéo $AC'$ sẽ cắt hai mặt phẳng song song $(BDA')$ và $(B'D'C)$ lần lượt tại $I$ và $J$. Hãy dự đoán $I$ và $J$ là trọng tâm của hai tam giác nào và đoạn $AC'$ bị chia thành ba phần có tỉ lệ ra sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hai mặt phẳng $(P) \parallel (Q)$. Đường thẳng $a$ nằm trong $(P)$, khẳng định nào đúng: $a \parallel (Q)$ hay $a$ cắt $(Q)$?

<details markdown="1">
<summary>Đáp án</summary>

Vì $(P) \parallel (Q)$ không có điểm chung nên mọi đường thẳng $a \subset (P)$ đều không có điểm chung với $(Q)$, tức **$a \parallel (Q)$**.

</details>

**Bài tập 2 (Thông hiểu).** Một hình lăng trụ ngũ giác (đáy là ngũ giác) có bao nhiêu mặt, bao nhiêu cạnh và bao nhiêu đỉnh?

<details markdown="1">
<summary>Đáp án</summary>

Có $7$ mặt ($2$ đáy ngũ giác + $5$ mặt bên bình hành), $15$ cạnh và $10$ đỉnh.

</details>

**Bài tập 3 (Vận dụng).** Ba mặt phẳng song song $(P) \parallel (Q) \parallel (R)$ chắn trên đường thẳng $d_1$ các điểm $A, B, C$ và trên $d_2$ các điểm $A', B', C'$. Biết $AB = 4\text{ cm}, BC = 6\text{ cm}$ và $A'C' = 15\text{ cm}$. Tính độ dài $A'B'$ và $B'C'$.

<details markdown="1">
<summary>Đáp án</summary>

Theo định lí Thalès trong không gian: $\dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{A'C'}{AC}$.
Ta có $AC = 4 + 6 = 10\text{ cm} \implies \dfrac{A'C'}{AC} = \dfrac{15}{10} = 1{,}5$.
Suy ra $A'B' = 4 \cdot 1{,}5 = 6\text{ cm}$ và $B'C' = 6 \cdot 1{,}5 = 9\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Chứng minh $(P) \parallel (Q)$:** Tìm **hai đường thẳng cắt nhau** trong $(P)$ cùng song song với $(Q)$.
- **Giao tuyến song song:** $(P) \parallel (Q)$ bị $(R)$ cắt $\implies$ hai giao tuyến song song nhau.
- **Định lí Thalès trong không gian:** Ba mặt phẳng song song chắn trên hai cát tuyến bất kì những đoạn thẳng tương ứng tỉ lệ.

</div>
