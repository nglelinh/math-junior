---
layout: thtt_article
title: "Bài giải đề thi Giải toán trên máy tính khoa học Hà Nội, 2014 – 2015"
slug: "08-bai-giai-de-thi-giai-toan-tren-may-tinh-khoa-hoc-ha-noi-2014-2015"
section: "Giải toán với máy tính"
author: "Huỳnh Kim Được, Đinh Hữu Lâm, Tạ Duy Phượng"
issue: 460
month: "10"
year: 2015
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/460/08-bai-giai-de-thi-giai-toan-tren-may-tinh-khoa-hoc-ha-noi-2014-2015/
---

*HUỲNH KIM ĐƯỢC (Sở GD–ĐT Hà Nội), ĐINH HỮU LÂM (GV THPT chuyên Nguyễn Huệ), TẠ DUY PHƯỢNG (Viện Toán học)*

Khác với các năm trước, đề thi năm 2015 của Sở Giáo dục và Đào tạo Hà Nội (THPT) gồm 3 bài (tổng 30 điểm), mỗi bài 5 câu, thời gian làm bài 60 phút: **Bài I** (10 điểm) trắc nghiệm nhiều lựa chọn (2 điểm/câu); **Bài II** (5 điểm) trắc nghiệm đúng–sai (1 điểm/câu); **Bài III** (15 điểm) điền đáp số kèm tóm tắt lời giải (3 điểm/câu). Lời giải dưới đây được trình bày trên máy tính **Casio fx-570 VN PLUS**.

## Bài I (10 điểm) — Trắc nghiệm nhiều lựa chọn

### Câu 1
Cho hàm số $f(x) = \cos x + \dfrac{\sqrt{x^4 + 1} - 1}{14x + 15}$ và $g(x) = \log_3 x + 2^x$. Giá trị của $f(g'(2))$ là:

- **A.** $0{,}8392$ &emsp; **B.** $-0{,}8390$ &emsp; **C.** $-0{,}8389$ &emsp; **D.** $0{,}8393$.

**Lời giải.** Tính đạo hàm của $g(x) = \dfrac{\ln x}{\ln 3} + 2^x$ tại $x = 2$ bằng phím $\dfrac{d}{dx}$ (chế độ Radian) và lưu vào biến nhớ `A`:

$$A = g'(2) = \frac{1}{2\ln 3} + 4\ln 2 \approx 3{,}227708336.$$

Thay `A` vào biểu thức $f(x)$:

$$f(A) = \cos A + \frac{\sqrt{A^4 + 1} - 1}{14A + 15} \approx -0{,}839020511.$$

Đáp án đúng là **B**.

### Câu 2
Giá trị nhỏ nhất của hàm số $f(x) = \dfrac{2x + 3}{\sqrt{x^2 + 2015}} + x^2 + x$ trên đoạn $[-1; 3]$ là:

- **A.** $-0{,}0223$ &emsp; **B.** $12{,}2000$ &emsp; **C.** $-2{,}1114$ &emsp; **D.** $-0{,}2059$.

**Lời giải.** Ta có:

$$f'(x) = \frac{4030 - 3x}{(x^2 + 2015)^{3/2}} + 2x + 1.$$

Dùng `SHIFT SOLVE` giải phương trình $f'(x) = 0$ với giá trị khởi tạo $x = 0$, thu được nghiệm $x_0 \approx -0{,}5222814326$ và lưu vào biến `A`. Vì $f'(-1) \approx -0{,}9554 < 0$ và $f'(0) > 0$, nên $x_0$ là điểm cực tiểu trên $[-1; 3]$. Tính $f(A) \approx -0{,}2059446342$.

Đáp án đúng là **D**.

### Câu 3
Tổng $\dfrac{4}{3} + \dfrac{16}{15} + \dfrac{36}{35} + \dots + \dfrac{2500}{2499}$ có giá trị là:

- **A.** $\dfrac{1300}{51}$ &emsp; **B.** $\dfrac{25}{51}$ &emsp; **C.** $\dfrac{1274}{51}$ &emsp; **D.** $\dfrac{1249}{51}$.

**Lời giải.**
*Cách 1.* Viết tổng dưới dạng:

$$\sum_{n=1}^{25} \frac{(2n)^2}{(2n)^2 - 1} = \sum_{n=1}^{25} \left(1 + \frac{1}{4n^2 - 1}\right) = 25 + \frac{1}{2}\sum_{n=1}^{25}\left(\frac{1}{2n - 1} - \frac{1}{2n + 1}\right) = 25 + \frac{1}{2}\left(1 - \frac{1}{51}\right) = \frac{1300}{51}.$$

*Cách 2.* Nhập trực tiếp phím tổng $\sum_{x=1}^{25} \dfrac{(2x)^2}{(2x)^2 - 1}$ trên máy tính cho kết quả $\dfrac{1300}{51}$.

Đáp án đúng là **A**.

### Câu 4
Chữ số thập phân thứ $2015$ sau dấu phẩy của phép chia $1357$ cho $19$ là:

- **A.** $3$ &emsp; **B.** $8$ &emsp; **C.** $6$ &emsp; **D.** $7$.

**Lời giải.** Ta có $\dfrac{1357}{19} = 71 + \dfrac{8}{19}$ là số thập phân vô hạn tuần hoàn chu kì $18$:

$$\frac{1357}{19} = 71,(421052631578947368).$$

Cụ thể, $\dfrac{8}{19} \approx 0{,}421052631$ với số dư $8 - 19 \times 0{,}421052631 = 11 \times 10^{-9}$; tiếp tục chia $\dfrac{11}{19}$ cho các chữ số tiếp theo $578947368$ và trở lại dư $8$. Vì $2015 = 18 \times 111 + 17$, chữ số thập phân thứ $2015$ là chữ số thứ $17$ của chu kì, tức là chữ số **$6$**.

Đáp án đúng là **C**.

### Câu 5
Trong hình chữ nhật $ABCD$ có điểm $E$ thỏa mãn $AE = 6,\; BE = 7,\; CE = 8$. Khi đó độ dài đoạn thẳng $DE$ là:

- **A.** $4{,}5826$ &emsp; **B.** $7{,}1414$ &emsp; **C.** $8{,}7750$ &emsp; **D.** $10{,}3441$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-08-b1-c5.svg' | relative_url }}" alt="Hình chữ nhật ABCD và điểm E">
  <figcaption>Hình vẽ minh họa Bài I — Câu 5.</figcaption>
</figure>

**Lời giải.** Kẻ $MN \parallel AB$ qua $E$ ($M \in AD,\; N \in BC$). Theo định lí Pythagore:

$$ED^2 = ME^2 + MD^2 = (AE^2 - AM^2) + NC^2 = AE^2 - BN^2 + (CE^2 - EN^2) = AE^2 + CE^2 - BE^2.$$

Thay số: $ED^2 = 6^2 + 8^2 - 7^2 = 51 \Rightarrow ED = \sqrt{51} \approx 7{,}1414$.

Đáp án đúng là **B**.

---

## Bài II (5 điểm) — Trắc nghiệm đúng–sai

### Câu 1
*Với mọi đa thức $P(x)$ có hệ số nguyên ta có $P(2015) - P(-996)$ không phải là số nguyên tố.*

**Lời giải.** **Sai.** Chọn $P(x) = x$, khi đó $P(2015) - P(-996) = 2015 - (-996) = 3011$, là một số nguyên tố.

### Câu 2
*Thể tích khối cầu ngoại tiếp hình lập phương có cạnh bằng $1$ là $4\sqrt{3}\pi$.*

**Lời giải.** **Sai.** Với hình lập phương cạnh $a$, tâm $O$ của khối cầu cách tâm $H$ của đáy một đoạn $OH = \dfrac{a}{2}$ và $HA = \dfrac{a}{\sqrt{2}}$, nên bán kính:

$$R = \sqrt{\left(\frac{a}{2}\right)^2 + \left(\frac{a}{\sqrt{2}}\right)^2} = \frac{a\sqrt{3}}{2}.$$

Khi $a = 1$, thể tích khối cầu là $V = \dfrac{4}{3}\pi R^3 = \dfrac{\sqrt{3}}{2}\pi \ne 4\sqrt{3}\pi$.

### Câu 3
*Gọi $S_1, S_2$ lần lượt là diện tích của hình (1), hình (2) trong hình vẽ dưới đây. Khi đó tỉ số $\dfrac{S_1}{S_2} = 1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-08-b2-c3.svg' | relative_url }}" alt="Một phần tư hình tròn và hai nửa đường tròn nhỏ">
  <figcaption>Hình vẽ minh họa Bài II — Câu 3.</figcaption>
</figure>

**Lời giải.** **Đúng.** Gọi $R$ là bán kính phần tư hình tròn lớn và $r = \dfrac{R}{2}$ là bán kính mỗi nửa hình tròn nhỏ. Diện tích phần tư hình tròn lớn là $S = \dfrac{1}{4}\pi R^2$, còn diện tích mỗi nửa hình tròn nhỏ là $S' = \dfrac{1}{2}\pi\left(\dfrac{R}{2}\right)^2 = \dfrac{S}{2}$. Do đó:

$$S = (S' - S_1) + S_1 + (S' - S_1) + S_2 = 2S' - S_1 + S_2 = S - S_1 + S_2 \implies S_1 = S_2 \implies \frac{S_1}{S_2} = 1.$$

### Câu 4
*Phương trình $2^x - x^3 + \sin x - 3 = 0$ có nghiệm duy nhất.*

**Lời giải.** **Sai.** Hàm số $f(x) = 2^x - x^3 + \sin x - 3$ liên tục trên $\mathbb{R}$ và có $f(-2) \approx 5{,}21 > 0,\; f(0) = -2 < 0,\; f(10) \approx 21{,}17 > 0$. Do đó phương trình có ít nhất hai nghiệm thuộc $(-2; 0)$ và $(0; 10)$ (khảo sát đồ thị bằng phần mềm Maple/Graph cho thấy phương trình có đúng hai nghiệm).

### Câu 5
*Số $2^{3^{2015}}$ có chữ số tận cùng là $8$.*

**Lời giải.** **Đúng.** Ta có $3^4 = 81 \equiv 1 \pmod{4}$ (và cũng đồng dư $1 \pmod{10}$), mà $2015 = 4 \times 503 + 3$ nên $3^{2015} \equiv 3^3 = 27 \equiv 3 \pmod{4}$. Vì chữ số tận cùng của $2^k$ tuần hoàn với chu kì $4$, nên $2^{3^{2015}}$ có cùng chữ số tận cùng với $2^3 = 8$ (hoặc $2^{27} = 134217728$), tức là chữ số $8$.

---

## Bài III (15 điểm) — Điền đáp số kèm tóm tắt lời giải

### Câu 1
Đồ thị hàm số $y = x^3 - x^2 - 3x + 2$ có hai điểm cực trị là $A, B$. Tính độ dài đoạn thẳng $AB$.

**Lời giải.** Hoành độ $x_A, x_B$ là nghiệm của $y' = 3x^2 - 2x - 3 = 0$. Theo định lí Vi-ét, $x_A + x_B = \dfrac{2}{3},\; x_Ax_B = -1$, suy ra:

$$(x_A - x_B)^2 = (x_A + x_B)^2 - 4x_Ax_B = \frac{4}{9} + 4 = \frac{40}{9}.$$

Mặt khác:

$$y_A - y_B = (x_A - x_B)\bigl[(x_A + x_B)^2 - x_Ax_B - (x_A + x_B) - 3\bigr] = -\frac{20}{9}(x_A - x_B).$$

Do đó:

$$AB^2 = (x_A - x_B)^2\left(1 + \frac{400}{81}\right) = \frac{40}{9}\cdot\frac{481}{81} = \frac{4 \times 4810}{27^2} \implies AB = \frac{2}{27}\sqrt{4810} \approx 5{,}1373.$$

*(Cách 2: Tính trực tiếp $x_{A,B} = \dfrac{1 \pm \sqrt{10}}{3},\; y_{A,B} = \dfrac{25 \mp 29\sqrt{10}}{27}$ rồi tính $AB$.)*

### Câu 2
Giải hệ phương trình:

$$\begin{cases} x^3 + 3x^2 + 4x + 4 = y^3 - 3y^2 + 4y, \\ 3^{y - 1} = y + x + 4 + \log_3(2 + x). \end{cases}$$

**Lời giải.** Phương trình thứ nhất viết lại thành:

$$(x + 1)^3 + (x + 1) = (y - 1)^3 + (y - 1).$$

Vì hàm số $f(t) = t^3 + t$ đồng biến trên $\mathbb{R}$, suy ra $x + 1 = y - 1 \Leftrightarrow y = x + 2$. Thay vào phương trình thứ hai (điều kiện $x > -2$):

$$3^{x + 1} - 2x - 6 - \log_3(2 + x) = 0.$$

Phương trình có nghiệm hiển nhiên $x_1 = 1 \Rightarrow y_1 = 3$. Dùng `SHIFT SOLVE` trên máy tính với giá trị khởi tạo $x = -2$ (hoặc gần $-1{,}9$) thu được nghiệm thứ hai $x_2 \approx -1{,}872130575 \Rightarrow y_2 \approx 0{,}1279$.

Vậy hệ có hai cặp nghiệm: $(1;\; 3)$ và $(-1{,}8721;\; 0{,}1279)$.

### Câu 3
Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình thang vuông tại $A$ và $D$. Mặt bên $SAD$ là tam giác đều cạnh bằng $2$ và nằm trong mặt phẳng vuông góc với $(ABCD)$. Góc giữa $SB$ và $(ABCD)$ bằng $30^\circ$, $CD = 4$. Tính thể tích khối chóp $S.ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/460/figures/fig-08-b3-c3.svg' | relative_url }}" alt="Hình chóp S.ABCD đáy hình thang vuông">
  <figcaption>Hình vẽ minh họa Bài III — Câu 3.</figcaption>
</figure>

**Lời giải.** Gọi $H$ là trung điểm của $AD$. Vì $\triangle SAD$ đều cạnh $2$ và $(SAD) \perp (ABCD)$ nên $SH \perp (ABCD)$ và $SH = \sqrt{3}$, $AH = 1$.

Góc giữa $SB$ và $(ABCD)$ là $\widehat{SBH} = 30^\circ$, suy ra:

$$HB = SH\cot 30^\circ = \sqrt{3}\cdot\sqrt{3} = 3 \implies AB = \sqrt{HB^2 - AH^2} = \sqrt{9 - 1} = 2\sqrt{2}.$$

Diện tích hình thang vuông $ABCD$ là $S_{ABCD} = \dfrac{1}{2}AD(AB + CD) = 2\sqrt{2} + 4$. Vậy thể tích khối chóp là:

$$V_{S.ABCD} = \frac{1}{3}SH \cdot S_{ABCD} = \frac{\sqrt{3}}{3}(2\sqrt{2} + 4) \approx 3{,}9424.$$

### Câu 4
Tính tổng các ước nguyên tố của số $2015^3 + 1859^3$.

**Lời giải.** Dùng phím `FACT` trên Casio fx-570 VN PLUS phân tích: $2015^3 = 5^3 \cdot 13^3 \cdot 31^3$ và $1859^3 = 11^3 \cdot 13^6$. Suy ra:

$$2015^3 + 1859^3 = 13^3\left(5^3 \cdot 31^3 + 11^3 \cdot 13^3\right) = 13^3 \cdot 6648082 = 13^3 \cdot 2 \cdot 7 \cdot 149 \cdot 3187.$$

Tổng các ước nguyên tố phân biệt của $2015^3 + 1859^3$ là:

$$2 + 7 + 13 + 149 + 3187 = 3358.$$

### Câu 5
Cho dãy số $(u_n)$ thỏa mãn $u_1 = 1,\; u_{n+1} = u_n + (n + 1)!$ với mọi $n \ge 1$. Tìm số tự nhiên $n$ lớn nhất để $u_n$ là số chính phương.

**Lời giải.** Ta có $u_n = 1! + 2! + 3! + \dots + n!$:
- $u_1 = 1 = 1^2$;
- $u_2 = 1 + 2 = 3$;
- $u_3 = 1 + 2 + 6 = 9 = 3^2$;
- $u_4 = 1 + 2 + 6 + 24 = 33$.

Với mọi $k \ge 5$, $k!$ chia hết cho $10$ nên có chữ số tận cùng là $0$. Do đó với mọi $n \ge 4$, $u_n = 33 + 5! + \dots + n!$ luôn có chữ số tận cùng là $3$, không thể là số chính phương. Vậy số tự nhiên $n$ lớn nhất thỏa mãn bài toán là $n = 3$.

---

**Kết luận.** Theo quy chế mới của kì thi *Giải toán trên máy tính* Hà Nội 2015, thí sinh làm bài và chấm trực tiếp trên máy tính với ba bài trắc nghiệm; tuy hình thức chấm thay đổi nhưng nội dung vẫn bám sát kiến thức toán phổ thông kết hợp kỹ năng sử dụng máy tính khoa học.
