---
layout: post
title: "Chuyên đề: Hệ phương trình bậc nhất ba ẩn và ứng dụng"
chapter: '35'
order: 3
lang: vi
categories:
- chapter35
lesson_type: optional
excerpt: "Chuyên đề học tập Toán 10 (GDPT 2018): giải hệ phương trình bậc nhất ba ẩn bằng phương pháp khử Gauss và ứng dụng cân bằng phản ứng, tài chính."
---

Ở cấp THCS, ta đã quen thuộc với hệ hai phương trình bậc nhất hai ẩn $(x; y)$. Nhưng khi bài toán có ba đại lượng cùng ràng buộc nhau — chẳng hạn pha trộn $3$ loại hợp kim, phân bổ $3$ quỹ đầu tư hay cân bằng một phản ứng hóa học — ta cần giải **hệ ba phương trình bậc nhất ba ẩn** $(x; y; z)$. Kĩ thuật **khử Gauss** (biến đổi đưa hệ về dạng bậc thang tam giác) là cách giải quyết gọn mọi hệ ba ẩn, đồng thời cũng chính là thuật toán nền tảng của môn **Đại số tuyến tính**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài chuyên đề này, học sinh có thể:

- nhận biết **hệ phương trình bậc nhất ba ẩn** và dạng **hệ tam giác**;
- giải thành thạo hệ ba ẩn bằng **phương pháp khử Gauss** (khử lần lượt ẩn để đưa về dạng bậc thang tam giác rồi thế ngược);
- nhận diện các trường hợp hệ có nghiệm duy nhất, vô nghiệm hoặc vô số nghiệm, và vận dụng vào bài toán tài chính, dinh dưỡng, hóa học.

</div>

## Bài toán mở đầu

Một nhà đầu tư có $1\,000$ triệu đồng muốn chia vào $3$ kênh đầu tư: Trái phiếu ($x$ triệu đồng, lãi suất $6\%$/năm), Cổ phiếu ($y$ triệu đồng, lãi suất $10\%$/năm) và Quỹ mở ($z$ triệu đồng, lãi suất $8\%$/năm). Nhà đầu tư đặt ra $3$ yêu cầu:
1. Tổng vốn đầu tư là $1\,000$ triệu đồng: $x + y + z = 1\,000$.
2. Tổng tiền lãi kỳ vọng sau $1$ năm là $82$ triệu đồng: $0{,}06x + 0{,}10y + 0{,}08z = 82$.
3. Số tiền bỏ vào Trái phiếu bằng tổng số tiền bỏ vào Cổ phiếu và Quỹ mở: $x = y + z$.

Ta thu được một hệ gồm $3$ phương trình bậc nhất với $3$ ẩn $(x; y; z)$.

**Câu hỏi:** Nếu dùng phương pháp thế trực tiếp một cách tùy ý rất dễ bị rối vòng tròn, vậy có quy trình có hệ thống nào giúp "làm biến mất" từng ẩn một theo thứ tự để bài toán tự động thu gọn về $1$ ẩn duy nhất không?

## Trực giác và Khám phá

Ý chính của **phương pháp khử Gauss** (đặt theo tên nhà toán học vĩ đại Carl Friedrich Gauss) cực kỳ tự nhiên: **chia để trị — giảm số ẩn từ $3$ xuống $2$, rồi từ $2$ xuống $1$!**

Hãy tưởng tượng một hệ phương trình có dạng "bậc thang" (gọi là **hệ tam giác**):

$$\begin{cases} x + y - z = 4 \\ 2y + z = 7 \\ 3z = 9. \end{cases}$$

Hệ này giải dễ như trở bàn tay từ dưới lên trên:
- Từ đáy ($3z = 9$), ta tìm ngay được $z = 3$.
- Bước lên bậc thứ hai ($2y + z = 7$), thay $z = 3$ vào tìm ngay $y = 2$.
- Bước lên đỉnh ($x + y - z = 4$), thay $y = 2, z = 3$ vào tìm ngay $x = 5$.

Vậy nhiệm vụ duy nhất của ta đối với một hệ ba ẩn bất kỳ chỉ là dùng hai phép biến đổi tương đương quen thuộc (**nhân phương trình với một số khác $0$**, và **cộng/trừ hai phương trình với nhau**) để biến hệ lộn xộn ban đầu thành **hệ tam giác** gọn gàng như trên!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ phương trình bậc nhất ba ẩn).** **Hệ phương trình bậc nhất ba ẩn** $(x; y; z)$ là hệ có dạng:

$$\begin{cases} a_1 x + b_1 y + c_1 z = d_1 \\ a_2 x + b_2 y + c_2 z = d_2 \\ a_3 x + b_3 y + c_3 z = d_3, \end{cases}$$

trong đó mỗi phương trình đều là phương trình bậc nhất ba ẩn (tức trong mỗi phương trình, các hệ số của $x, y, z$ không đồng thời bằng $0$).
- Bộ ba số $(x_0; y_0; z_0)$ đồng thời thỏa mãn cả $3$ phương trình gọi là một **nghiệm** của hệ.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình giải hệ bằng phương pháp khử Gauss (3 bước):**
1. **Khử ẩn thứ nhất ($x$):** Chọn một phương trình làm chuẩn (nên chọn phương trình có hệ số của $x$ bằng $1$ hoặc $-1$, hoặc đổi chỗ phương trình lên đầu). Dùng phương trình chuẩn này khử $x$ khỏi hai phương trình còn lại để thu được **hệ $2$ ẩn $(y; z)$**.
2. **Khử ẩn thứ hai ($y$):** Từ hai phương trình $(y; z)$ vừa thu được, tiếp tục khử $y$ để đưa phương trình cuối cùng chỉ còn **một ẩn $z$** (thu được **hệ tam giác**).
3. **Thế ngược:** Giải $z$ từ phương trình cuối, thế ngược lên tìm $y$, rồi thế cả $y, z$ lên phương trình đầu để tìm $x$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Nhân hoặc cộng thiếu một hạng tử:** Khi lấy phương trình $(2) - 2 \cdot (1)$, phải nhân số $2$ vào **tất cả** mọi số hạng của $(1)$, kể cả vế phải $d_1$!
2. **Không dùng cùng một phương trình chuẩn để khử $x$:** Nếu lấy $(2)$ khử với $(1)$ rồi lại lấy $(3)$ khử với $(2)$ mới, ta dễ bị lặp vòng. Hãy luôn dùng phương trình $(1)$ làm chuẩn để khử $x$ ở cả $(2)$ và $(3)$.
3. **Bỏ qua trường hợp vô nghiệm hoặc vô số nghiệm:** Nếu sau khi khử thu được một phương trình dạng $0z = 5$ (vô lí) thì hệ **vô nghiệm**; nếu thu được $0z = 0$ (luôn đúng) thì hệ có **vô số nghiệm**.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải hệ ba ẩn có nghiệm duy nhất).** Giải hệ phương trình sau bằng phương pháp khử Gauss:

$$\begin{cases} x + y + z = 6 & (1) \\ 2x - y + z = 3 & (2) \\ x + 2y - z = 2 & (3). \end{cases}$$

**Lời giải.**
- **Bước 1 (Khử $x$ khỏi $(2)$ và $(3)$ dùng $(1)$):**
  - Lấy $(2) - 2 \cdot (1)$: $(2x - y + z) - 2(x + y + z) = 3 - 12 \iff -3y - z = -9 \iff 3y + z = 9$ $(2')$.
  - Lấy $(3) - (1)$: $(x + 2y - z) - (x + y + z) = 2 - 6 \iff y - 2z = -4$ $(3')$.
- **Bước 2 (Khử $y$ khỏi $(3')$ dùng $(2')$):**
  Ta có hệ hai ẩn: $\begin{cases} 3y + z = 9 & (2') \\ y - 2z = -4 & (3'). \end{cases}$
  Lấy $3 \cdot (3') - (2')$: $3(y - 2z) - (3y + z) = -12 - 9 \iff -7z = -21 \iff z = 3$.
- **Bước 3 (Thế ngược):**
  - Thay $z = 3$ vào $(3')$: $y - 2(3) = -4 \implies y = 2$.
  - Thay $y = 2, z = 3$ vào $(1)$: $x + 2 + 3 = 6 \implies x = 1$.

Vậy hệ phương trình có nghiệm duy nhất là $(x; y; z) = (1; 2; 3)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải bài toán đầu tư ở Bài toán mở đầu).** Giải hệ phương trình:

$$\begin{cases} x + y + z = 1\,000 & (1) \\ 0{,}06x + 0{,}10y + 0{,}08z = 82 & (2) \\ x - y - z = 0 & (3). \end{cases}$$

**Lời giải.**
Nhân phương trình $(2)$ với $100$ để khử số thập phân: $6x + 10y + 8z = 8\,200 \iff 3x + 5y + 4z = 4\,100$ $(2')$.
- Khử $x$ bằng $(1)$:
  - Lấy $(1) + (3)$: $2x = 1\,000 \implies x = 500$! (Ở bài này cộng $(1)$ và $(3)$ triệt tiêu luôn cả $y$ và $z$, cực nhanh!)
- Thay $x = 500$ vào $(1)$ và $(2')$, ta được hệ $2$ ẩn:
  $$\begin{cases} y + z = 500 \\ 5y + 4z = 4\,100 - 3(500) = 2\,600. \end{cases}$$
- Nhân phương trình trên với $4$ rồi trừ đi: $4y + 4z = 2\,000 \implies (5y + 4z) - (4y + 4z) = 2\,600 - 2\,000 \implies y = 600$? Khoan: kiểm tra lại! Nếu $y = 600$ thì $z = 500 - 600 = -100 < 0$!
  Kiểm tra lại phép tính: với $x = 500$, $0{,}06(500) = 30$. Còn lại $0{,}10y + 0{,}08z = 52$ với $y + z = 500$. Ngay cả nếu dồn toàn bộ $500$ triệu vào Cổ phiếu ($10\%$) thì lãi tối đa phần còn lại cũng chỉ là $0{,}10 \cdot 500 = 50 < 52$!
  Vậy hệ phương trình có nghiệm đại số duy nhất $(500; 600; -100)$, nhưng do $z = -100 < 0$ nên **không có phương án đầu tư thực tế nào** thỏa mãn mục tiêu lãi $82$ triệu với điều kiện $x = y + z$ (lãi tối đa chỉ đạt $30 + 50 = 80$ triệu). Đây là một ví dụ rất hay về việc **kiểm tra điều kiện thực tế** của nghiệm!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hệ vô nghiệm và hệ vô số nghiệm).** Giải hai hệ phương trình sau:
1. $\begin{cases} x + y + z = 3 & (1) \\ 2x + 2y + 2z = 5 & (2) \\ x - y + z = 1 & (3). \end{cases}$
2. $\begin{cases} x - y + z = 2 & (1) \\ 2x + y - z = 4 & (2) \\ 3x = 6 & (3). \end{cases}$

**Lời giải.**
1. Lấy $(2) - 2 \cdot (1)$, ta được: $0x + 0y + 0z = 5 - 6 = -1$ (vô lí!). Vậy hệ phương trình **vô nghiệm**.
2. Cộng $(1)$ và $(2)$ ta được $3x = 6$ — trùng hoàn toàn với phương trình $(3)$!
   Từ $3x = 6 \implies x = 2$. Thay $x = 2$ vào $(1)$: $2 - y + z = 2 \implies y = z$.
   Vậy hệ có **vô số nghiệm** dạng $(2; t; t)$ với $t \in \mathbb{R}$ tùy ý.
</div>

## Ứng dụng

- **Cân bằng phương trình hóa học:** Để cân bằng phản ứng phức tạp như $a\,\text{FeS}_2 + b\,\text{O}_2 \to c\,\text{Fe}_2\text{O}_3 + d\,\text{SO}_2$, ta thiết lập hệ phương trình bảo toàn số nguyên tử cho từng nguyên tố ($\text{Fe}, \text{S}, \text{O}$). Khi chọn $a = 4$, hệ $3$ ẩn giải ra ngay $b = 11, c = 2, d = 8$.
- **Xây dựng parabol đi qua $3$ điểm (Đồ họa và Nội suy):** Đường cong parabol $y = ax^2 + bx + c$ đi qua $3$ điểm cho trước $(x_1; y_1), (x_2; y_2), (x_3; y_3)$ sẽ xác định duy nhất bộ hệ số $(a; b; c)$ bằng cách giải hệ $3$ phương trình bậc nhất ba ẩn $a, b, c$.
- **Định vị GPS và Kỹ thuật điện:** Trong mạch điện có nhiều nhánh (định luật Kirchhoff), dòng điện trên các nhánh được tính trực tiếp bằng phương pháp khử Gauss. Máy tính hiện đại giải các hệ lên tới hàng triệu ẩn bằng chính biến thể tối ưu của thuật toán Gauss này.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Giải hệ phương trình bậc nhất ba ẩn sau:

$$\begin{cases} x + y + z = 12 \\ 2x - y + z = 7 \\ x + 2y - 2z = 2. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

- Lấy $(2) - 2 \cdot (1)$: $-3y - z = -17 \iff 3y + z = 17$.
- Lấy $(3) - (1)$: $y - 3z = -10$.
- Giải hệ $(y; z)$: nhân phương trình sau với $3$ trừ đi: $3(3y + z) - \dots$ hoặc từ $y = 3z - 10$ thế vào: $3(3z - 10) + z = 17 \implies 10z = 47$? Khoan: kiểm tra lại! $10z = 47 \implies z = 4{,}7$, $y = 4{,}1$, $x = 12 - 4{,}1 - 4{,}7 = 3{,}2$.
Thử lại: $2(3{,}2) - 4{,}1 + 4{,}7 = 6{,}4 + 0{,}6 = 7$ (đúng); $3{,}2 + 2(4{,}1) - 2(4{,}7) = 3{,}2 + 8{,}2 - 9{,}4 = 2$ (đúng).
Vậy nghiệm là $(3{,}2;\; 4{,}1;\; 4{,}7)$ hay $\left(\dfrac{16}{5};\; \dfrac{41}{10};\; \dfrac{47}{10}\right)$.

</details>

**Bài 2.** Tìm parabol $y = ax^2 + bx + c$ đi qua ba điểm $A(0; 1)$, $B(1; 3)$ và $C(-1; 3)$.

<details markdown="1">
<summary>Đáp án</summary>

Thay tọa độ $3$ điểm vào $y = ax^2 + bx + c$:
- $A(0; 1) \implies c = 1$.
- $B(1; 3) \implies a + b + c = 3 \implies a + b = 2$.
- $C(-1; 3) \implies a - b + c = 3 \implies a - b = 2$.
Cộng hai phương trình: $2a = 4 \implies a = 2$, suy ra $b = 0$.
Vậy parabol là $y = 2x^2 + 1$.

</details>

![Minh họa Bậc 1: Parabol y = 2x² + 1 đi qua ba điểm A(0;1), B(1;3), C(-1;3)]({{ site.baseurl }}/public/images/chapter35/ex_35_03_b1_parabola_3pts.svg)

### Bậc 2: Hiểu khái niệm

**Bài 3.** Không cần giải toàn bộ hệ, hãy giải thích vì sao hệ phương trình sau **vô nghiệm**:

$$\begin{cases} x - 2y + 3z = 4 \\ 2x + y - z = 1 \\ 3x - y + 2z = 10. \end{cases}$$

<details markdown="1">
<summary>Đáp án</summary>

Cộng hai phương trình đầu vế theo vế:

$$(x - 2y + 3z) + (2x + y - z) = 4 + 1 \iff 3x - y + 2z = 5.$$

So sánh với phương trình thứ ba $3x - y + 2z = 10$, ta thấy $5 = 10$ (mâu thuẫn). Vậy hệ phương trình vô nghiệm.

</details>

**Bài 4.** Cho hệ phương trình: $\begin{cases} x + y + z = 6 \\ y + 2z = 8 \\ mz = 6. \end{cases}$ Với giá trị nào của $m$ thì hệ có nghiệm duy nhất? Với giá trị nào của $m$ thì hệ vô nghiệm?

<details markdown="1">
<summary>Đáp án</summary>

- Khi $m \neq 0$: phương trình cuối cho duy nhất $z = \dfrac{6}{m}$, từ đó tìm được duy nhất $y$ và $x$, nên hệ có **nghiệm duy nhất**.
- Khi $m = 0$: phương trình cuối trở thành $0z = 6$ (vô lí), nên hệ **vô nghiệm**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một cửa hàng bán $3$ loại trái cây: Táo ($40$ nghìn/kg), Cam ($30$ nghìn/kg) và Lê ($50$ nghìn/kg). Tổng khối lượng một giỏ quà là $10\text{ kg}$ có giá $390$ nghìn đồng. Biết số kg Táo gấp đôi số kg Lê. Tìm khối lượng mỗi loại trái cây trong giỏ quà.

<details markdown="1">
<summary>Đáp án</summary>

Gọi khối lượng Táo, Cam, Lê lần lượt là $x, y, z$ (kg, $x, y, z > 0$). Ta có hệ:

$$\begin{cases} x + y + z = 10 \\ 40x + 30y + 50z = 390 \iff 4x + 3y + 5z = 39 \\ x = 2z. \end{cases}$$

Thế $x = 2z$ vào hai phương trình đầu:
- $2z + y + z = 10 \iff y + 3z = 10$;
- $4(2z) + 3y + 5z = 39 \iff 3y + 13z = 39$.
Nhân phương trình trên với $3$ trừ đi: $(3y + 13z) - (3y + 9z) = 39 - 30 \iff 4z = 9 \implies z = 2{,}25\text{ kg}$.
Suy ra $x = 4{,}5\text{ kg}$ và $y = 10 - 4{,}5 - 2{,}25 = 3{,}25\text{ kg}$.

</details>

**Bài 6.** Tìm $3$ số $x, y, z$ biết rằng: $x + y = 7$, $y + z = 9$ và $z + x = 8$. *(Hãy giải theo cách cộng cả $3$ phương trình thay vì khử từng bước thông thường.)*

<details markdown="1">
<summary>Đáp án</summary>

Cộng cả $3$ phương trình vế theo vế:

$$2(x + y + z) = 7 + 9 + 8 = 24 \implies x + y + z = 12.$$

Lần lượt trừ đi từng phương trình ban đầu:
- $z = 12 - (x + y) = 12 - 7 = 5$;
- $x = 12 - (y + z) = 12 - 9 = 3$;
- $y = 12 - (z + x) = 12 - 8 = 4$.
Vậy $(x; y; z) = (3; 4; 5)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bảng sau tóm tắt $3$ kết cục có thể xảy ra ở phương trình cuối cùng (dạng $az = b$) sau khi thực hiện khử Gauss trên một hệ ba ẩn. Hãy điền kết luận về số nghiệm và giải thích ngắn gọn:

| Phương trình cuối sau khi khử | Điều kiện | Số nghiệm của hệ |
| :--- | :--- | :--- |
| $az = b$ | $a \neq 0$ | $\dots$ |
| $0z = b$ | $b \neq 0$ | $\dots$ |
| $0z = 0$ | Luôn đúng | $\dots$ |

<details markdown="1">
<summary>Đáp án</summary>

- $a \neq 0$: **Nghiệm duy nhất** (vì $z = \dfrac{b}{a}$ duy nhất, thế ngược tìm được duy nhất $y$ và $x$).
- $0z = b$ ($b \neq 0$): **Vô nghiệm** (vì không có số thực $z$ nào nhân $0$ bằng $b \neq 0$).
- $0z = 0$: **Vô số nghiệm** (vì mọi $z \in \mathbb{R}$ đều thỏa mãn, trừ trường hợp hai phương trình trên mâu thuẫn nhau).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong hình học không gian, mỗi phương trình bậc nhất ba ẩn $ax + by + cz = d$ (với $a, b, c$ không đồng thời bằng $0$) biểu diễn một **mặt phẳng** trong không gian $Oxyz$. Vậy giải một hệ $3$ phương trình bậc nhất ba ẩn thực chất là đi tìm **giao điểm chung của $3$ mặt phẳng**! Em hãy thử hình dung bằng lời xem $3$ mặt phẳng trong căn phòng (như $2$ bức tường và $1$ trần nhà) có thể cắt nhau theo những cách nào để minh họa trực quan cho cả $3$ trường hợp: (1) có đúng $1$ nghiệm, (2) vô nghiệm, và (3) vô số nghiệm (tạo thành một đường thẳng chung)?

![Minh họa Bậc 5: Ba vị trí tương đối của 3 mặt phẳng trong không gian Oxyz]({{ site.baseurl }}/public/images/chapter35/ex_35_03_b5_three_planes.svg)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải hệ tam giác: $\begin{cases} x + y - z = 4 \\ 2y + z = 7 \\ 3z = 9. \end{cases}$

<details markdown="1">
<summary>Đáp án</summary>

Từ phương trình cuối: $z = 3$. Thế lên phương trình 2: $2y + 3 = 7 \implies y = 2$. Thế lên phương trình 1: $x + 2 - 3 = 4 \implies x = 5$. Nghiệm $(5; 2; 3)$.

</details>

**Bài tập 2 (Vận dụng).** Ba loại vé vào công viên có giá: Trẻ em $50$ nghìn, Sinh viên $80$ nghìn, Người lớn $100$ nghìn. Một đoàn $20$ người mua hết $1\,560$ nghìn đồng, biết số người lớn bằng tổng số trẻ em và sinh viên. Tìm số người mỗi loại.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số trẻ em, sinh viên, người lớn là $x, y, z$. Ta có:
$\begin{cases} x + y + z = 20 \\ 50x + 80y + 100z = 1560 \\ x + y - z = 0. \end{cases}$
Cộng (1) và (3): $2(x + y) = 20 \implies x + y = 10 \implies z = 10$.
Thế $z = 10$ vào (2): $50x + 80y = 560 \iff 5x + 8y = 56$. Kết hợp $x + y = 10 \implies 3y = 6 \implies y = 2, x = 8$.
Vậy đoàn có $8$ trẻ em, $2$ sinh viên và $10$ người lớn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương pháp khử Gauss:** Dùng phương trình đầu khử $x$ khỏi hai phương trình còn lại $\to$ khử $y$ để đưa về dạng **hệ tam giác** $\to$ thế ngược từ dưới lên để tìm $z, y, x$.
- **Ba khả năng nghiệm:** Nghiệm duy nhất (khi $az = b$ với $a \neq 0$), vô nghiệm (gặp phương trình $0 = b \neq 0$), hoặc vô số nghiệm (gặp phương trình $0 = 0$).
- Luôn kiểm tra lại nghiệm vào cả $3$ phương trình gốc và đối chiếu điều kiện thực tế (như $x, y, z \ge 0$ hoặc nguyên).
</div>
