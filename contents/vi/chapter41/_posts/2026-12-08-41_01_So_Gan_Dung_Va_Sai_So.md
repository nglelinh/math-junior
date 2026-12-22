---
layout: post
title: "Số gần đúng và sai số"
chapter: '41'
order: 1
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Số gần đúng, sai số tuyệt đối, sai số tương đối, độ chính xác d và cách viết số quy tròn."
---

Diện tích hình tròn bán kính $R = 2\text{ cm}$ chính xác là $S = 4\pi\text{ cm}^2$. Nếu ta bấm máy tính lấy $S \approx 12{,}56\text{ cm}^2$, giá trị đó gọi là **số gần đúng**. Để đánh giá một phép đo đạc hay tính toán gần đúng là tốt hay kém, ta cần đo **sai số tuyệt đối**, **sai số tương đối** và biết cách **quy tròn** hợp lí.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt số đúng $\overline{a}$ và số gần đúng $a$;
- tính **sai số tuyệt đối** $\Delta_a = \lvert \overline{a} - a \rvert$ và **sai số tương đối** $\delta_a = \dfrac{\Delta_a}{\lvert a \rvert}$;
- xác định số quy tròn của số gần đúng khi biết độ chính xác $d$ (viết dưới dạng $\overline{a} = a \pm d$).

</div>

## Bài toán mở đầu

Trong một dự án khoa học, bạn An dùng thước kẹp đo đường kính một sợi dây đồng thu được kết quả $2{,}5\text{ mm} \pm 0{,}05\text{ mm}$. Cùng lúc đó, bạn Bình đọc tài liệu thiên văn biết khoảng cách từ Trái Đất đến Mặt Trăng được đo bằng tia laser là $384\,400\text{ km} \pm 1\text{ km}$. Nhìn vào con số sai lệch $0{,}05\text{ mm}$ so với $1\text{ km}$, một bạn học sinh nhận xét rằng phép đo của An chính xác hơn phép đo khoảng cách Mặt Trăng rất nhiều lần.

**Câu hỏi:** Nhận xét đó có hợp lí không? Làm thế nào để so sánh công bằng độ chính xác giữa hai phép đo có kích thước chênh lệch hàng tỉ lần như vậy?

## Trực giác và Khám phá

Trong thực tế đo đạc và tính toán, ta hiếm khi nắm được **số đúng** $\overline{a}$ (chẳng hạn $\pi$, $\sqrt{2}$, hay chiều dài thực tế của một con đường) mà chỉ thu được **số gần đúng** $a$. Độ chênh lệch $\Delta_a = \lvert \overline{a} - a \rvert$ cho biết số gần đúng lệch khỏi số đúng tối đa bao nhiêu đơn vị — đó là **sai số tuyệt đối**.

Tuy nhiên, sai số tuyệt đối đứng một mình chưa nói hết chất lượng phép đo! Sai lệch $1\text{ cm}$ khi đo bề rộng quyển sách ($20\text{ cm}$) là rất tệ, nhưng sai lệch $1\text{ cm}$ khi đo chiều dài sân vận động ($100\text{ m}$) lại cực kì chính xác. Vì vậy, ta cần chia sai số tuyệt đối cho chính độ lớn $\lvert a \rvert$ của đại lượng đang đo để được **sai số tương đối**:

$$\delta_a = \dfrac{\Delta_a}{\lvert a \rvert}.$$

Quay lại bài toán mở đầu:
- Phép đo sợi dây đồng của An có sai số tương đối tối đa $\dfrac{0{,}05}{2{,}5} = 0{,}02 = 2\%$.
- Phép đo khoảng cách Mặt Trăng có sai số tương đối tối đa $\dfrac{1}{384\,400} \approx 0{,}0000026 = 0{,}00026\%$.

Như vậy phép đo khoảng cách Mặt Trăng chính xác hơn gấp hàng nghìn lần!

Ngoài ra, khi biết một số gần đúng $a$ có độ chính xác $d$ (tức là $\overline{a} = a \pm d$), các chữ số ở hàng nhỏ hơn độ sai lệch $d$ không còn đáng tin cậy nữa. Do đó ta cần **quy tròn** $a$ đến hàng đứng ngay bên trái hàng của chữ số khác $0$ đầu tiên của $d$ để tránh tạo cảm giác chính xác giả tạo.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Sai số tuyệt đối và sai số tương đối).** Cho $a$ là số gần đúng của số đúng $\overline{a}$:
- **Sai số tuyệt đối** của $a$ là $\Delta_a = \lvert \overline{a} - a \rvert$. Nếu $\Delta_a \le d$ thì ta nói $a$ là số gần đúng của $\overline{a}$ với **độ chính xác $d$**, kí hiệu $\overline{a} = a \pm d$ (tức là $a - d \le \overline{a} \le a + d$).
- **Sai số tương đối** của $a$ (với $a \neq 0$) là $\delta_a = \dfrac{\Delta_a}{\lvert a \rvert} \le \dfrac{d}{\lvert a \rvert}$ (thường viết dưới dạng phần trăm). Sai số tương đối càng nhỏ thì phép đo càng chính xác.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc viết số quy tròn khi biết độ chính xác $d$.**
Để tìm số quy tròn của số gần đúng $a$ với độ chính xác $d$ cho trước:
1. Tìm **hàng của chữ số khác $0$ đầu tiên** (tính từ trái sang phải) của $d$.
2. Quy tròn số $a$ đến **hàng đứng ngay bên trái** hàng vừa tìm được (theo quy tắc làm tròn thông thường: chữ số bỏ đi đầu tiên $\ge 5$ thì làm tròn lên, $< 5$ thì giữ nguyên).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **So sánh độ chính xác bằng sai số tuyệt đối:** Hai phép đo có đơn vị hoặc độ lớn khác nhau không thể so sánh trực tiếp qua $d$, mà phải tính sai số tương đối $\delta_a \le \dfrac{d}{\lvert a \rvert}$.
- **Quy tròn sai hàng:** Nếu $d = 0{,}02$ (chữ số $2$ ở hàng phần trăm), nhiều bạn quy tròn $a$ đến hàng phần trăm. Đúng ra phải quy tròn đến hàng liền kề bên trái là **hàng phần mười**! Tương tự, nếu $d = 500$ (hàng trăm) thì quy tròn đến **hàng nghìn**.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (So sánh hai phép đo qua sai số tương đối).** Một phép đo chiều dài sân trường cho kết quả $50\text{ m} \pm 0{,}2\text{ m}$; một phép đo độ dày quyển sách cho $2\text{ cm} \pm 0{,}1\text{ cm}$. Phép đo nào chính xác hơn?

**Lời giải.**
- Sai số tương đối của phép đo sân trường: $\delta_1 \le \dfrac{0{,}2}{50} = 0{,}004 = 0{,}4\%$.
- Sai số tương đối của phép đo quyển sách: $\delta_2 \le \dfrac{0{,}1}{2} = 0{,}05 = 5\%$.

Vì $0{,}4\% < 5\%$ nên phép đo sân trường **chính xác hơn** nhiều (dù sai số tuyệt đối $0{,}2\text{ m}$ lớn hơn $0{,}1\text{ cm}$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Ước lượng sai số của $\sqrt{2}$).** Biết $\sqrt{2} = 1{,}41421356\ldots$ Nếu lấy số gần đúng $a = 1{,}41$, hãy đánh giá sai số tuyệt đối và sai số tương đối.

**Lời giải.**
Ta có $1{,}41 < \sqrt{2} < 1{,}415$, suy ra sai số tuyệt đối:

$$\Delta_a = \lvert \sqrt{2} - 1{,}41 \rvert < 1{,}415 - 1{,}41 = 0{,}005.$$

Từ đó, sai số tương đối là:

$$\delta_a = \dfrac{\Delta_a}{1{,}41} < \dfrac{0{,}005}{1{,}41} \approx 0{,}00355 \approx 0{,}35\%.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Viết số quy tròn).** Hãy viết số quy tròn của các số gần đúng sau:
a) $a = 23{,}4768$ với độ chính xác $d = 0{,}02$;
b) $a = 4\,562\,130$ với độ chính xác $d = 3\,000$.

**Lời giải.**
a) Trong $d = 0{,}02$, chữ số khác $0$ đầu tiên là $2$ nằm ở **hàng phần trăm**. Ta quy tròn $a$ đến hàng liền kề bên trái là **hàng phần mười**: $23{,}5$.
b) Trong $d = 3\,000$, chữ số khác $0$ đầu tiên là $3$ nằm ở **hàng nghìn**. Ta quy tròn $a$ đến hàng liền kề bên trái là **hàng chục nghìn**: $4\,560\,000$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Sai số khi tính chu vi hình chữ nhật).** Một mảnh vườn hình chữ nhật có chiều dài và chiều rộng đo được là $a = 12{,}4\text{ m} \pm 0{,}1\text{ m}$ và $b = 8{,}2\text{ m} \pm 0{,}1\text{ m}$. Hãy viết chu vi $P$ của mảnh vườn dưới dạng $P_0 \pm d$.

**Lời giải.**
Ta có $12{,}3 \le a \le 12{,}5$ và $8{,}1 \le b \le 8{,}3$.
Do đó chu vi $P = 2(a + b)$ thỏa mãn:

$$2(12{,}3 + 8{,}1) \le P \le 2(12{,}5 + 8{,}3) \iff 40{,}8 \le P \le 41{,}6.$$

Với giá trị trung tâm $P_0 = 2(12{,}4 + 8{,}2) = 41{,}2\text{ m}$, sai số tối đa là $d = 0{,}4\text{ m}$. Vậy $P = 41{,}2\text{ m} \pm 0{,}4\text{ m}$.
</div>

## Ứng dụng

- **Khoa học và đo lường kĩ thuật:** Mọi dụng cụ đo (cân điện tử, đồng hồ bấm giây, máy đo laser) đều có sai số hệ thống $d$. Kĩ sư dùng sai số tương đối để quyết định thiết bị có đạt chuẩn kiểm định hay không.
- **Công bố số liệu dân số và kinh tế:** Khi thống kê dân số quốc gia hay sản lượng lương thực, số liệu thu thập luôn có độ lệch nhất định, nên các báo cáo chính thức đều viết dưới dạng số quy tròn hợp lí theo độ chính xác $d$.
- **Gia công cơ khí chính xác:** Bản vẽ chi tiết máy thường ghi kích thước kèm dung sai (ví dụ $25{,}00\text{ mm} \pm 0{,}02\text{ mm}$) để đảm bảo các linh kiện lắp ráp vừa khít với nhau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc quy tròn số gần đúng và sai số]({{ site.baseurl }}/public/images/chapter41/ex_41_01_rounding_err.svg)

Viết số quy tròn của mỗi số gần đúng sau:
1. $a = 17{,}284$ với độ chính xác $d = 0{,}03$.
2. $a = 842\,910$ với độ chính xác $d = 400$.

<details markdown="1">
<summary>Đáp án</summary>

1. Chữ số khác $0$ đầu tiên của $d = 0{,}03$ ở hàng phần trăm $\implies$ quy tròn $a$ đến hàng phần mười được $17{,}3$.
2. Chữ số khác $0$ đầu tiên của $d = 400$ ở hàng trăm $\implies$ quy tròn $a$ đến hàng nghìn được $843\,000$.

</details>

### Bậc 2: Hiểu khái niệm

Một cân điện tử hiển thị khối lượng một gói hàng là $500\text{ g}$ với sai số tương đối không vượt quá $0{,}5\%$. Hãy tìm sai số tuyệt đối tối đa $d$ (theo gam) và viết kết quả khối lượng đúng dưới dạng $a \pm d$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $\delta \le \dfrac{d}{500} = 0{,}5\% = 0{,}005 \implies d = 500 \cdot 0{,}005 = 2{,}5\text{ g}$.
Vậy khối lượng gói hàng là $500\text{ g} \pm 2{,}5\text{ g}$.

</details>

### Bậc 3: Phân tích và Chứng minh

Một chiếc đồng hồ bấm giây có sai số tuyệt đối tối đa $\Delta_t = 0{,}2\text{ giây}$ cho mỗi lần bấm đo.
1. Nếu dùng đồng hồ này đo một bạn chạy $100\text{ m}$ hết $12{,}5\text{ giây}$, sai số tương đối tối đa là bao nhiêu phần trăm?
2. Nếu muốn dùng chiếc đồng hồ này để đo một quãng thời gian sao cho sai số tương đối không vượt quá $0{,}5\%$, thì quãng thời gian cần đo phải dài tối thiểu bao nhiêu giây?

<details markdown="1">
<summary>Đáp án</summary>

1. Sai số tương đối tối đa: $\delta \le \dfrac{0{,}2}{12{,}5} = 0{,}016 = 1{,}6\%$.
2. Ta cần $\dfrac{0{,}2}{t} \le 0{,}5\% = 0{,}005 \implies t \ge \dfrac{0{,}2}{0{,}005} = 40\text{ giây}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **sai số tuyệt đối ($\Delta_a$)** và **sai số tương đối ($\delta_a$)** theo bảng tiêu chí: công thức, đơn vị đo, và mục đích sử dụng. Cho biết phát biểu sau đúng hay sai: *"Khi quy tròn một số gần đúng $a = 12{,}3456$ đến hàng phần trăm được $12{,}35$, thì sai số tuyệt đối do làm tròn gây ra không vượt quá $0{,}005$."*

<details markdown="1">
<summary>Đáp án</summary>

| Tiêu chí | Sai số tuyệt đối ($\Delta_a$) | Sai số tương đối ($\delta_a$) |
| :--- | :--- | :--- |
| Công thức | $\lvert \overline{a} - a \rvert$ | $\dfrac{\Delta_a}{\lvert a \rvert}$ |
| Đơn vị đo | Cùng đơn vị với đại lượng đo | Không có đơn vị (thường viết theo $\%$) |
| Mục đích sử dụng | Biết khoảng lệch tối đa $a \pm d$ | So sánh độ chính xác giữa các phép đo khác cỡ |

Phát biểu trên **đúng**. Khi quy tròn đến hàng phần trăm ($0{,}01$), nửa độ dài một đơn vị hàng làm tròn là $0{,}005$, nên khoảng cách từ số ban đầu đến số quy tròn luôn $\le 0{,}005$ (cụ thể ở đây $\lvert 12{,}35 - 12{,}3456 \rvert = 0{,}0044 < 0{,}005$).

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu một hình vuông có cạnh đo được là $x = 10\text{ cm} \pm 0{,}1\text{ cm}$ (sai số tương đối $1\%$), thì khi tính **diện tích** $S = x^2$, sai số tương đối của diện tích $S$ xấp xỉ bao nhiêu phần trăm? (Gợi ý: tính giá trị nhỏ nhất $9{,}9^2$ và lớn nhất $10{,}1^2$ rồi so với $100$.)
2. Tại sao trong phân số xấp xỉ $\pi \approx \dfrac{22}{7}$ và $\pi \approx \dfrac{355}{113}$, phân số $\dfrac{355}{113}$ lại nổi tiếng suốt hàng thế kỉ? Hãy thử bấm máy tính kiểm tra sai số tuyệt đối của cả hai phân số này so với $\pi = 3{,}14159265\ldots$

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết số quy tròn của số gần đúng $a = 3{,}14159$ biết độ chính xác $d = 0{,}005$.

<details markdown="1">
<summary>Đáp án</summary>

Độ chính xác $d = 0{,}005$ ứng với hàng phần trăm $\implies$ số quy tròn là $3{,}14$.

</details>

**Bài tập 2 (Thông hiểu).** Nếu lấy $\pi \approx 3{,}14$ thay cho $\pi = 3{,}14159\ldots$ thì sai số tuyệt đối mắc phải nhỏ hơn $0{,}002$. Hãy ước lượng sai số tương đối (theo phần trăm).

<details markdown="1">
<summary>Đáp án</summary>

$\delta \le \dfrac{0{,}002}{3{,}14} \approx 0{,}00064 \approx 0{,}064\%$.

</details>

**Bài tập 3 (Vận dụng).** Dân số một tỉnh được công bố là $1\,846\,520 \pm 500$ người. Hãy viết số quy tròn của số gần đúng $1\,846\,520$.

<details markdown="1">
<summary>Đáp án</summary>

Vì độ chính xác $d = 500$ (chữ số $5$ ở hàng trăm), ta làm tròn đến hàng liền kề bên trái là **hàng nghìn**: $1\,847\,000$ người.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Sai số tuyệt đối:** $\Delta_a = \lvert \overline{a} - a \rvert \le d$; viết dưới dạng $\overline{a} = a \pm d$.
- **Sai số tương đối:** $\delta_a = \dfrac{\Delta_a}{\lvert a \rvert} \le \dfrac{d}{\lvert a \rvert}$ dùng để so sánh độ chính xác giữa hai phép đo khác cỡ.
- **Quy tắc quy tròn:** Tìm hàng của chữ số khác $0$ đầu tiên của $d$, rồi làm tròn $a$ đến hàng đứng ngay bên trái hàng đó.
</div>
