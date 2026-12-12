---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 327)"
slug: "08-giai-bai-ky-truoc-327"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 331
month: "01"
year: 2005
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/331/08-giai-bai-ky-truoc-327/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/327. (Lớp 6)

*Bạn Sáu viết $7$ số khác nhau, mỗi số gồm $7$ chữ số phân biệt từ các chữ số $1, 2, 3, 4, 5, 6, 7$. Hỏi bạn Sáu có thể viết được đẳng thức sao cho tổng các lũy thừa bậc $7$ của một vài số (phân biệt) trong $7$ số này bằng tổng các lũy thừa bậc $7$ của tất cả các số (phân biệt) còn lại?*

**Lời giải.** Ta biết rằng số dư trong phép chia một số tự nhiên cho $9$ đúng bằng số dư trong phép chia cho $9$ của tổng các chữ số của số tự nhiên này. Bảy số mà bạn Sáu viết đều có tổng các chữ số là $1 + 2 + 3 + 4 + 5 + 6 + 7 = 28$, chia cho $9$ dư $1$, do đó mỗi số bạn Sáu viết đều chia cho $9$ dư $1$.

Suy ra số dư trong phép chia lũy thừa bậc $7$ của mỗi số đó cho $9$ cũng bằng $1$.

Như vậy, không thể tách các lũy thừa bậc $7$ của bảy số đã viết thành hai nhóm sao cho tổng các lũy thừa ở nhóm này bằng tổng các lũy thừa ở nhóm còn lại. Tức là bạn Sáu không thể viết được đẳng thức theo yêu cầu của bài toán.

*Nhận xét:* Bài toán này tương đối khó đối với các bạn lớp 6, có ít bạn tham gia giải. Một số bạn lập luận thiếu chính xác do không xét hết các trường hợp hoặc chỉ đưa ra một vài số cụ thể. Các bạn có lời giải tốt đến từ Yên Bái, Hà Nội, Thanh Hóa, Nghệ An, Khánh Hòa. — *NGUYỄN XUÂN BÌNH*

## Bài T2/327. (Lớp 7)

*Chứng minh rằng*

$$\frac{1}{65} < \frac{1}{5^3} + \frac{1}{6^3} + \dots + \frac{1}{n^3} + \dots + \frac{1}{2004^3} < \frac{1}{40}$$

*trong đó tổng gồm $2000$ số hạng.*

**Lời giải.** Đặt

$$A = \frac{1}{5^3} + \frac{1}{6^3} + \dots + \frac{1}{n^3} + \dots + \frac{1}{2004^3}$$

Với $n > 1$, ta có $0 < (n - 1)n(n + 1) = n^3 - n < n^3 \Rightarrow \dfrac{1}{n^3} < \dfrac{1}{(n - 1)n(n + 1)}$.

Sử dụng BĐT trên lần lượt với $n$ bằng $5, 6, 7, \dots, 2004$ được:

$$A = \frac{1}{5^3} + \frac{1}{6^3} + \frac{1}{7^3} + \dots + \frac{1}{2004^3} < \frac{1}{4 \cdot 5 \cdot 6} + \frac{1}{5 \cdot 6 \cdot 7} + \frac{1}{6 \cdot 7 \cdot 8} + \dots + \frac{1}{2003 \cdot 2004 \cdot 2005} \qquad (1)$$

Mặt khác, từ $\dfrac{1}{(n - 1)(n + 1)} = \dfrac{1}{2}\left(\dfrac{1}{n - 1} - \dfrac{1}{n + 1}\right)$ có $\dfrac{1}{(n - 1)n(n + 1)} = \dfrac{1}{2}\left[\dfrac{1}{(n - 1)n} - \dfrac{1}{n(n + 1)}\right]$.

Thay các số hạng trong vế phải của (1) theo phân tích trên, ta được

$$A < \frac{1}{2}\left(\frac{1}{4 \cdot 5} - \frac{1}{5 \cdot 6} + \frac{1}{5 \cdot 6} - \frac{1}{6 \cdot 7} + \dots + \frac{1}{2003 \cdot 2004} - \frac{1}{2004 \cdot 2005}\right)$$
$$A < \frac{1}{2}\left(\frac{1}{4 \cdot 5} - \frac{1}{2004 \cdot 2005}\right) < \frac{1}{2} \cdot \frac{1}{4 \cdot 5} = \frac{1}{40}$$

Với $n > 1$, ta có $\dfrac{1}{n^3} > \dfrac{1}{n(n + 1)(n + 2)}$. Nên

$$A = \frac{1}{5^3} + \frac{1}{6^3} + \frac{1}{7^3} + \dots + \frac{1}{2004^3} > \frac{1}{5 \cdot 6 \cdot 7} + \frac{1}{6 \cdot 7 \cdot 8} + \frac{1}{7 \cdot 8 \cdot 9} + \dots + \frac{1}{2004 \cdot 2005 \cdot 2006} \qquad (2)$$

Lại vì $\dfrac{1}{n(n + 2)} = \dfrac{1}{2}\left(\dfrac{1}{n} - \dfrac{1}{n + 2}\right) \Rightarrow \dfrac{1}{n(n + 1)(n + 2)} = \dfrac{1}{2}\left[\dfrac{1}{n(n + 1)} - \dfrac{1}{(n + 1)(n + 2)}\right]$.

Thay các số hạng trong vế phải của (2) theo phân tích trên ta được

$$A > \frac{1}{2}\left(\frac{1}{5 \cdot 6} - \frac{1}{6 \cdot 7} + \dots + \frac{1}{2004 \cdot 2005} - \frac{1}{2005 \cdot 2006}\right)$$
$$A > \frac{1}{2}\left(\frac{1}{5 \cdot 6} - \frac{1}{2005 \cdot 2006}\right) > \frac{1}{2}\left(\frac{1}{30} - \frac{1}{390}\right) = \frac{12}{2 \cdot 390} = \frac{1}{65}$$

Vậy $\dfrac{1}{65} < \dfrac{1}{5^3} + \dfrac{1}{6^3} + \dots + \dfrac{1}{n^3} + \dots + \dfrac{1}{2004^3} < \dfrac{1}{40}$.

*Nhận xét:* Có khá đông bạn tham gia giải bài toán này và hầu hết có lời giải đúng (các bạn lớp 6, 7 ở Bắc Giang, Phú Thọ, Hải Dương, Thanh Hóa, Nghệ An, Nam Định, Hải Phòng, Quảng Trị, Hà Nam, Khánh Hòa, Vĩnh Phúc, Quảng Bình, Gia Lai). — *NGUYỄN ANH DŨNG*

## Bài T3/327

*Tìm mọi số nguyên $x$ sao cho $x^3 - 2x^2 + 7x - 7$ chia hết cho $x^2 + 3$.*

**Lời giải.** Đặt $A = x^3 - 2x^2 + 7x - 7 = x(x^2 + 3) - 2(x^2 + 3) + 4x - 1$.

Do đó $A$ chia hết cho $x^2 + 3 \Leftrightarrow 4x - 1$ chia hết cho $x^2 + 3$ (1).

Vì $4x \ne 1$ và $4x \ne -1$ thì từ (1) có $(4x - 1)(4x + 1) = 16x^2 - 1 = 16(x^2 + 3) - 49$ chia hết cho $x^2 + 3$. Suy ra $49$ chia hết cho $x^2 + 3$.

Vì $x^2 + 3 \ge 3$ nên chỉ có thể $x^2 + 3 = 49$ (2) hoặc $x^2 + 3 = 7$ (3). Dễ thấy (2) vô nghiệm nguyên, còn từ (3) tìm được $x_1 = 2$ hoặc $x_2 = -2$. Với $x_2 = -2$ thì không thỏa mãn (1). Thử lại $x_1 = 2$ thỏa mãn (1) nên thỏa mãn đề bài.

*Nhận xét:* Từ (1) khá nhiều bạn đặt $\dfrac{4x - 1}{x^2 + 3} = t$ nguyên rồi xét biệt số, cách này dài hơn. Nhiều bạn không chú ý $4x - 1$ có thể âm hoặc không thử lại dẫn đến sai; khá nhiều bạn dùng kí hiệu $\Leftrightarrow$ không chính xác. Rất nhiều bạn học sinh THCS khắp các tỉnh thành có lời giải gọn. — *VIỆT HẢI*

## Bài T4/327

*Giải phương trình*

$$4x^2 - 4x - 10 = \sqrt{8x^2 - 6x - 10}$$

**Lời giải.** *(Của bạn Nguyễn Tiến Thanh, 9C, THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ).*

Điều kiện:

$$\begin{cases} 4x^2 - 4x - 10 \ge 0 \\ 8x^2 - 6x - 10 \ge 0 \end{cases} \qquad (*)$$

**Cách 1.** $(1) \Leftrightarrow (2x - 1)^2 - 11 = \sqrt{(2x - 1)(4x - 1) - 11}$ (2).

Đặt $2x - 1 = a \Rightarrow 4x - 1 = 2a + 1$. Khi đó $(2) \Leftrightarrow a^2 - 11 = \sqrt{a(2a + 1) - 11}$

$$\Rightarrow (a^2 - 11)^2 = a(2a + 1) - 11 \Leftrightarrow a^4 - 24a^2 - a + 132 = 0 \Leftrightarrow (a - 4)(a + 3)(a^2 + a - 11) = 0$$

- Nếu $a = 4 \Rightarrow x = \dfrac{5}{2}$ (thỏa mãn $(*)$).
- Nếu $a = -3 \Rightarrow x = -1$ (không thỏa mãn $(*)$).
- Nếu $a^2 + a - 11 = 0 \Rightarrow 4x^2 - 2x - 11 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{1 + 3\sqrt{5}}{4} \text{ (không thỏa mãn } (*)) \\ x = \dfrac{1 - 3\sqrt{5}}{4} \text{ (thỏa mãn } (*)) \end{array}\right.$

Vậy nghiệm của PT (1) là $x = \dfrac{5}{2}$ và $x = \dfrac{1 - 3\sqrt{5}}{4}$.

**Cách 2.** Đặt $\sqrt{8x^2 - 6x - 10} = a$ ($a \ge 0$). Theo đề bài ta có

$$a^2 - a = (8x^2 - 6x - 10) - (4x^2 - 4x - 10) \Leftrightarrow a^2 - a + \frac{1}{4} = 4x^2 - 2x + \frac{1}{4} \Leftrightarrow \left(a - \frac{1}{2}\right)^2 = \left(2x - \frac{1}{2}\right)^2$$

- Nếu $a - \dfrac{1}{2} = 2x - \dfrac{1}{2} \Rightarrow 2x^2 - 3x - 5 = 0 \Leftrightarrow x = -1$ (loại) hoặc $x = \dfrac{5}{2}$ (thỏa mãn $(*)$).
- Nếu $a - \dfrac{1}{2} = \dfrac{1}{2} - 2x \Rightarrow 4x^2 - 2x - 11 = 0 \Rightarrow x = \dfrac{1 + 3\sqrt{5}}{4}$ (loại) hoặc $x = \dfrac{1 - 3\sqrt{5}}{4}$ (thỏa mãn $(*)$).

Vậy nghiệm của PT (1) là $x = \dfrac{5}{2}$ và $x = \dfrac{1 - 3\sqrt{5}}{4}$.

*Nhận xét:* Nhiều bạn giải bằng cách biến đổi tương đương nhưng dễ sai ở bước kiểm tra điều kiện $(*)$. Các bạn có lời giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hải Dương, Thanh Hóa, Quảng Trị, Đà Nẵng, Khánh Hòa, TP Hồ Chí Minh. — *TRẦN HỮU NAM*

## Bài T5/327

*Chứng minh rằng*

$$\left(1 + \frac{1}{a^3}\right)\left(1 + \frac{1}{b^3}\right)\left(1 + \frac{1}{c^3}\right) \ge \frac{729}{512}$$

*trong đó $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 6$.*

**Lời giải.** Đặt $A = \left(1 + \dfrac{1}{a^3}\right)\left(1 + \dfrac{1}{b^3}\right)\left(1 + \dfrac{1}{c^3}\right)$, ta có

$$A = 1 + \left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) + \left(\frac{1}{a^3b^3} + \frac{1}{b^3c^3} + \frac{1}{c^3a^3}\right) + \frac{1}{a^3b^3c^3}$$

Áp dụng BĐT Cô-si cho hai tổng trong dấu ngoặc ta được:

$$A \ge 1 + \frac{3}{abc} + \frac{3}{a^2b^2c^2} + \frac{1}{a^3b^3c^3} = \left(1 + \frac{1}{abc}\right)^3$$

Lại theo BĐT Cô-si, ta có $abc \le \left(\dfrac{a + b + c}{3}\right)^3 = 8$, hay $\dfrac{1}{abc} \ge \dfrac{1}{8}$.

Suy ra $A \ge \left(1 + \dfrac{1}{8}\right)^3 = \dfrac{729}{512}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 2$.

*Nhận xét:* Tòa soạn nhận được 208 lời giải của bạn đọc ở hầu hết các tỉnh thành, trong đó có tới 207 lời giải đúng (có 1 bạn lớp 5 ở Hà Nội và 2 bạn lớp 6 ở Thanh Hóa). — *PHAN DOÃN THOẠI*

## Bài T6/327

*Hai đường tròn tâm $O_1$ bán kính $R_1$ và tâm $O_2$ bán kính $R_2$ cắt nhau tại hai điểm $A, B$. Tiếp tuyến với đường tròn $(O_1)$ tại $A$ cắt đường tròn $(O_2)$ tại $C$. Tiếp tuyến với đường tròn $(O_2)$ tại $A$ cắt đường tròn $(O_1)$ tại $D$. Gọi $M$ là giao điểm của hai đường thẳng $AB$ và $CD$. Gọi $N$ là trung điểm của $CD$. Chứng minh rằng $\widehat{CAM} = \widehat{DAN}$ và $\dfrac{MC}{MD} = \dfrac{R_2^2}{R_1^2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/gbkt-t6-327.svg' | relative_url }}" alt="Hình vẽ Bài T6/327 — Hai đường tròn (O1), (O2) cắt nhau tại A, B">
  <figcaption>Hình vẽ Bài T6/327</figcaption>
</figure>

**Lời giải.**

- Ta có $\widehat{ACB} = \widehat{DAB}$ (cùng chắn cung $\overset{\frown}{AB}$ của đường tròn $O_1$) (1), và $\widehat{CAB} = \widehat{ADB}$ (cùng chắn cung $\overset{\frown}{AB}$ của đường tròn $O_2$) (2). Nên $\triangle BAC \backsim \triangle BDA$ (3). Suy ra $\dfrac{BA}{BD} = \dfrac{BC}{BA} = \dfrac{R_2}{R_1}$.

Từ (1) và (2) ta có $\widehat{CBM} = \widehat{DBM}$. Từ đó

$$\frac{MC}{MD} = \frac{BC}{BD} = \frac{BC}{BA} \times \frac{BA}{BD} = \frac{R_2^2}{R_1^2}$$

Nếu $AD$ và $AC$ là các đường kính thì $AB \perp CA$ và $B$ trùng với $M$, từ (3) cũng suy ra đẳng thức trên.

- Gọi $I$ là trung điểm $AD$, khi đó $NI \parallel AC$ và $NI = \dfrac{1}{2}AC$. Ta có

$$\widehat{AIN} + \widehat{IAC} = \widehat{AIN} + \widehat{DAB} + \widehat{BAC} = \widehat{AIN} + \widehat{BCA} + \widehat{BAC} = 180^\circ$$

mà $\widehat{ABC} + \widehat{BCA} + \widehat{BAC} = 180^\circ$ nên $\widehat{AIN} = \widehat{ABC}$ (4).

Lại có $\dfrac{NI}{IA} = \dfrac{AC}{AD} = \dfrac{BC}{AB}$ (theo (3)). Cùng với (4) suy ra $\triangle AIN \backsim \triangle ABC$ nên $\widehat{CAM} = \widehat{DAN}$.

*Nhận xét:* Khi 2 đường tròn bằng nhau thì $\triangle CAD$ cân và $M \equiv N$. Bài toán này có thể suy ra từ định lí Steiner. Các bạn có lời giải tốt đến từ Phú Thọ, Hải Dương, Hưng Yên, Thái Bình, Nam Định, Thanh Hóa, Nghệ An, Đà Nẵng, Khánh Hòa, Đắk Lắk. — *VŨ KIM THỦY*

## Bài T7/327

*Tứ giác $ABCD$ nội tiếp đường tròn bán kính $R$ và ngoại tiếp đường tròn bán kính $r$. Chứng minh rằng $R \ge r\sqrt{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/gbkt-t7-327.svg' | relative_url }}" alt="Hình vẽ Bài T7/327 — Tứ giác ABCD vừa nội tiếp (O, R) vừa ngoại tiếp (I, r)">
  <figcaption>Hình vẽ Bài T7/327</figcaption>
</figure>

**Lời giải.** *(Của nhiều bạn).* Đặt $AB = a, BC = b, CD = c, DA = d$. Từ giả thiết $ABCD$ là tứ giác ngoại tiếp ta có $a + c = b + d$. Từ đó

$$S_{ABCD} = \frac{1}{2}(a + b + c + d)r = (a + c)r \qquad (1)$$

Lại có $2S_{ABC} \le ab$, $2S_{ACD} \le cd$, nên $2S_{ABCD} \le ab + cd$. Tương tự $2S_{ABCD} \le bc + ad$. Do đó

$$4S_{ABCD} \le ab + cd + bc + ad = (a + c)(b + d)$$

suy ra $4S_{ABCD} \le (a + c)^2$ (2).

Từ (1), (2) có $S_{ABCD}^2 \ge 4r^2 S_{ABCD} \Rightarrow S_{ABCD} \ge 4r^2$ (3).

Mặt khác $S_{ABCD} \le \dfrac{1}{2}AC \cdot BD \le 2R^2$ (4).

Từ (3), (4) có $4r^2 \le S_{ABCD} \le 2R^2$. Suy ra $R \ge r\sqrt{2}$. Đẳng thức xảy ra khi tứ giác $ABCD$ là hình vuông.

*Nhận xét:* Một số bạn dùng Định lí Ptô-lê-mê hoặc công thức $S_{ABCD} = \sqrt{abcd}$ cũng cho lời giải đúng (lưu ý nên chứng minh lại dưới dạng bổ đề). Nhiều bạn ở Hà Nội, Phú Thọ, Vĩnh Phúc, Hà Nam, Thanh Hóa, Đắk Lắk, Khánh Hòa, Bến Tre, Bạc Liêu, TP Hồ Chí Minh có lời giải gọn. — *HỒ QUANG VINH*

## Bài T8/327

*Hai dãy số $(x_n)$ và $(y_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi: $x_1 = -1, y_1 = 1$,*

$$x_{n+1} = -3x_n^2 - 2x_ny_n + 8y_n^2, \qquad y_{n+1} = 2x_n^2 + 3x_ny_n - 2y_n^2 \quad \text{với mọi } n = 1, 2, 3, \dots$$

*Tìm tất cả các số nguyên tố $p$ sao cho $x_p + y_p$ không chia hết cho $p$.*

**Lời giải.** *(Của bạn Bùi Nguyễn Quốc Thanh, lớp 11, THPT Sa Đéc, Thị xã Sa Đéc, Đồng Tháp).*

- Trước hết ta chứng minh $x_n + 2y_n = 1$ (1) $\forall n \ge 1$ bằng quy nạp. Với $n = 1$ hệ thức (1) đúng. Giả sử (1) đúng với $n = k$. Từ điều kiện đầu bài ta có $x_{k+1} + 2y_{k+1} = (x_k + 2y_k)^2 = 1$. Vậy (1) được chứng minh.
- Ta lại có

$$x_{n+1} = -(x_n + 2y_n)(3x_n - 4y_n) = -3x_n + 4y_n$$
$$y_{n+1} = (x_n + 2y_n)(2x_n - y_n) = 2x_n - y_n$$
$$\Rightarrow x_{n+2} = -3x_{n+1} + 4y_{n+1} = -3x_{n+1} + 4(2x_n - y_n) = -3x_{n+1} + 8x_n - (x_{n+1} + 3x_n) = -4x_{n+1} + 5x_n$$

Vậy $(x_n)$ là dãy truy hồi cấp 2 tuyến tính. Phương trình đặc trưng của nó có hai nghiệm $\lambda_1 = 1, \lambda_2 = -5$. Ta tính được

$$x_n = \frac{1}{3}\left[1 - 4(-5)^{n-1}\right], \qquad y_n = \frac{1 - 2(-5)^{n-1}}{3}$$

Từ đó

$$x_n + y_n = \frac{2\left[1 - (-5)^{n-1}\right]}{3} \qquad (2)$$

- Nếu $p$ là số nguyên tố khác $3$ và $5$ thì theo định lí Phecma nhỏ có $3(x_p + y_p) \;\vdots\; p \Rightarrow (x_p + y_p) \;\vdots\; p$.
- Thử trực tiếp với $p = 3$ hoặc $p = 5$ ta đều có $x_p + y_p$ không chia hết cho $p$.

Kết luận: $p = 3$ hoặc $p = 5$.

*Nhận xét:* Điểm mấu chốt là tính tổng $x_n + y_n$ theo $n$. Các bạn có lời giải tốt đến từ Bến Tre, Quảng Ngãi, Đà Lạt, Bắc Giang, Hải Phòng, Nghệ An, Hưng Yên, Đà Nẵng. — *ĐẶNG HÙNG THẮNG*

## Bài T9/327

*Các số thực dương $a, b, c, d$ thỏa mãn $a \le b \le c \le d$ và $bc \le ad$. Chứng minh rằng*

$$a^b \cdot b^c \cdot c^d \cdot d^a \ge a^d \cdot b^a \cdot c^b \cdot d^c$$

**Lời giải.** *(Của đa số các bạn).* Ta có

$$a^b b^c c^d d^a \ge a^d d^c c^b b^a \Leftrightarrow \ln(a^b b^c c^d d^a) \ge \ln(a^d d^c c^b b^a)$$
$$\Leftrightarrow b\ln a + c\ln b + d\ln c + a\ln d \ge d\ln a + c\ln d + b\ln c + a\ln b$$
$$\Leftrightarrow (d - b)(\ln c - \ln a) \ge (c - a)(\ln d - \ln b) \qquad (2)$$

Nếu $a = c$ hoặc $b = d$ thì (1) hiển nhiên đúng. Xét $a \ne c$ và $b \ne d$. Khi đó

$$(2) \Leftrightarrow \frac{\ln c - \ln a}{c - a} \ge \frac{\ln d - \ln b}{d - b} \quad \text{hay} \quad \frac{\ln\frac{c}{a}}{\left(\frac{c}{a} - 1\right)a} \ge \frac{\ln\frac{d}{b}}{\left(\frac{d}{b} - 1\right)b} \qquad (3)$$

Xét hàm số $f(x) = \dfrac{\ln x}{x - 1}$, $x \in (1, +\infty)$. Ta có $f'(x) = \dfrac{x - 1 - x\ln x}{x(x - 1)^2}$ và hàm số $g(x) = x - 1 - x\ln x$ có $g'(x) < 0$ với $x > 1$. Suy ra $f'(x) < 0$ khi $x > 1$ và vì vậy hàm số $f(x)$ nghịch biến trong $(1, +\infty)$.

Suy ra $f\!\left(\dfrac{c}{a}\right) \ge f\!\left(\dfrac{d}{b}\right)$ (do $1 < \dfrac{c}{a} \le \dfrac{d}{b}$), hay

$$\frac{\ln\frac{c}{a}}{\frac{c}{a} - 1} \ge \frac{\ln\frac{d}{b}}{\frac{d}{b} - 1} \quad \text{và vì vậy} \quad \frac{\ln\frac{c}{a}}{\left(\frac{c}{a} - 1\right)a} \ge \frac{\ln\frac{d}{b}}{\left(\frac{d}{b} - 1\right)b}$$

Từ đó suy ra điều phải chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b$ và $c = d$.

*Nhận xét:* Bài toán trên chính là trường hợp riêng (không cần điều kiện $bc \le ad$) của bài 7.19 trong Tuyển tập *"Các đề thi vô địch 19 nước"*. — *NGUYỄN VĂN MẬU*

## Bài T10/327

*Xét hàm số $f_n(x) = e^{-x} \cdot \sum_{m=0}^{n} \dfrac{x^m}{m!}$, trong đó $x$ là số thực dương và $n$ là số nguyên dương.*

*1) Chứng minh rằng với mỗi số thực dương $k$ với $0 < k < 1$ và mỗi số nguyên dương $n$ thì phương trình $f_n(x) = k$ có nghiệm duy nhất.*

*2) Gọi $\alpha_n$ là nghiệm của phương trình trên. Tìm $\lim\limits_{n \to +\infty} \dfrac{1}{\alpha_n}$.*

**Lời giải.**

1) Ta có

$$f_n'(x) = e^{-x}\left(\sum_{m=0}^{n-1} \frac{x^m}{m!} - \sum_{m=0}^{n} \frac{x^m}{m!}\right) = -e^{-x} \cdot \frac{x^n}{n!} < 0 \quad \text{với mọi } x > 0$$

Do đó $f_n(x)$ với $0 \le x < +\infty$ là hàm số nghịch biến.

Chú ý $f_n(0) = 1$ và $\lim\limits_{x \to +\infty} f_n(x) = 0$ do với mỗi $m \in \mathbb{N}$ thì $\lim\limits_{x \to +\infty} \dfrac{x^m}{e^x} = 0$.

Áp dụng Định lí Bônxanô–Côsi cho hàm số liên tục $f_n(x)$ ta suy ra với mọi $k \in (0, 1)$ tồn tại duy nhất một số $\alpha_n > 0$ mà $f_n(\alpha_n) = k$.

2) Chú ý rằng $k = f_n(\alpha_n) < f_{n+1}(\alpha_n)$ và $f_{n+1}(x)$ với $0 < x < +\infty$ là hàm số nghịch biến nên ta có $\alpha_n < \alpha_{n+1}$. Như vậy $0 < \alpha_1 < \alpha_2 < \alpha_3 < \dots$.

Tiếp theo ta sẽ chứng minh $\{\alpha_n\}_{n=1}^{\infty}$ là dãy số không bị chặn trên (1).

Thật vậy: giả sử (1) không đúng, tức là dãy số $\{\alpha_n\}_{n=1}^{\infty}$ bị chặn trên. Khi đó tồn tại giới hạn hữu hạn $\lim\limits_{n \to +\infty} \alpha_n = \alpha$, $0 < \alpha < +\infty$. Một mặt

$$\lim_{n \to +\infty}\left(1 + \frac{\alpha_n}{n}\right)^n = \lim_{n \to +\infty}\left(1 + \frac{\alpha_n}{n}\right)^{\frac{n}{\alpha_n} \cdot \alpha_n} = e^{\alpha} \qquad (2)$$

Mặt khác

$$\left(1 + \frac{\alpha_n}{n}\right)^n = \sum_{m=0}^{n} C_n^m \left(\frac{\alpha_n}{n}\right)^m = \sum_{m=0}^{n} \frac{n(n - 1)\dots(n - m + 1)}{m!} \cdot \left(\frac{\alpha_n}{n}\right)^m < \sum_{m=0}^{n} \frac{\alpha_n^m}{m!} = e^{\alpha_n} f_n(\alpha_n) = k \cdot e^{\alpha_n} \to k \cdot e^{\alpha} \quad \text{khi } n \to \infty \qquad (3)$$

Ta thấy (2) và (3) mâu thuẫn với nhau vì $0 < k < 1$. Vậy (1) đúng. Hệ quả là $\lim\limits_{n \to +\infty} \dfrac{1}{\alpha_n} = 0$.

*Nhận xét:* Đây là bài toán giải tích khó. Các bạn có lời giải tốt đến từ Bắc Giang, Hòa Bình, Hưng Yên, Vĩnh Phúc, Nam Định, Cần Thơ. — *NGUYỄN MINH ĐỨC*

## Bài T11/327

*Cho tam giác $ABC$ với $BC = a, CA = b, AB = c$ nội tiếp đường tròn bán kính $R$. Gọi $l_a, l_b, l_c$ là độ dài ba đường phân giác và $r_a, r_b, r_c$ là bán kính các đường tròn bàng tiếp tương ứng với các góc $A, B, C$. Chứng minh rằng:*

$$\frac{l_a^2 \cdot l_b^2 \cdot l_c^2}{a^2 b^2 c^2} \le \left(\frac{r_a + r_b + r_c}{6R}\right)^3$$

**Lời giải.** *(Của bạn Lê Đức Lợi, $9^1$, THCS Hồng Bàng, Q. 5, TP Hồ Chí Minh).*

Trước hết xin nhắc lại hai đẳng thức quen thuộc trong tam giác:

$$\cos A + \cos B + \cos C = 1 + \frac{r}{R} \qquad (1)$$
$$r_a + r_b + r_c = 4R + r \qquad (2)$$

Trở lại việc chứng minh bài toán. Ta có:

$$l_a = \frac{2bc\cos\frac{A}{2}}{b + c} \le \frac{2bc\cos\frac{A}{2}}{2\sqrt{bc}} = \sqrt{bc}\cos\frac{A}{2} \Rightarrow l_a^2 \le bc\cos^2\frac{A}{2} = bc\frac{1 + \cos A}{2}$$

Tương tự, ta có $l_b^2 \le ca\dfrac{1 + \cos B}{2}$; $l_c^2 \le ab\dfrac{1 + \cos C}{2}$.

Sử dụng BĐT Cô-si thì:

$$l_a^2 l_b^2 l_c^2 \le \frac{1}{8}a^2b^2c^2(1 + \cos A)(1 + \cos B)(1 + \cos C) \le \frac{1}{8}a^2b^2c^2\left(\frac{1 + \cos A + 1 + \cos B + 1 + \cos C}{3}\right)^3$$
$$= \frac{1}{8}a^2b^2c^2\left(\frac{4 + \frac{r}{R}}{3}\right)^3 = \frac{1}{8}a^2b^2c^2\left(\frac{4R + r}{3R}\right)^3 = a^2b^2c^2\left(\frac{r_a + r_b + r_c}{6R}\right)^3 \quad (\text{theo } (1), (2))$$

Suy ra $\dfrac{l_a^2 l_b^2 l_c^2}{a^2 b^2 c^2} \le \left(\dfrac{r_a + r_b + r_c}{6R}\right)^3$. Đẳng thức xảy ra $\Leftrightarrow \triangle ABC$ đều.

*Nhận xét:* Bạn Lương Xuân Bách (12T, THPT chuyên Hưng Yên) đã đề xuất và chứng minh BĐT mạnh hơn: $\dfrac{l_a^2}{bc} + \dfrac{l_b^2}{ca} + \dfrac{l_c^2}{ab} \le \dfrac{r_a + r_b + r_c}{2R}$. Các bạn có lời giải tốt đến từ Hà Tĩnh, Nghệ An, Thanh Hóa, Đồng Nai, Quảng Ngãi, Phú Thọ, Yên Bái, Hà Nội. — *NGUYỄN MINH HÀ*

## Bài T12/327

*Cho tứ diện $A_1A_2A_3A_4$ ngoại tiếp mặt cầu tâm $O$. Gọi $B_i$ là tiếp điểm của mặt cầu với mặt đối diện với đỉnh $A_i$ ($i = 1, 2, 3, 4$). Chứng minh rằng trong các góc tạo bởi mỗi cặp cạnh $OB_1, OB_2, OB_3, OB_4$ thì tồn tại một góc $\alpha$ có $\sin\alpha \le \dfrac{2\sqrt{2}}{3}$.*

**Lời giải.** *(Của Nguyễn Quang Huy, 11A1, THPT chuyên Hùng Vương, Việt Trì, Phú Thọ).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/gbkt-t12-327.svg' | relative_url }}" alt="Hình vẽ Bài T12/327 — Tứ diện A1A2A3A4 ngoại tiếp mặt cầu tâm O">
  <figcaption>Hình vẽ Bài T12/327</figcaption>
</figure>

Gọi $S_i$ là diện tích $\triangle A_jA_kA_l$, đối diện với đỉnh $A_i$; $\{i, j, k, l\} = \{1, 2, 3, 4\}$ và $c_{ij} = \widehat{A_iA_j}$. Gọi $(A_k, A_l)$ là độ lớn nhị diện cạnh $A_iA_j$ của tứ diện $A_1A_2A_3A_4$.

Mặt cầu tâm $O$ chính là mặt cầu nội tiếp tứ diện $A_1A_2A_3A_4$, tiếp xúc với $(A_jA_kA_l)$ ở $B_i$ và do đó mặt phẳng $(OB_iB_j)$ vuông góc với cạnh $A_kA_l$. Đặt $\alpha_{ij} = \widehat{B_iOB_j}$ và gọi $\widehat{B_iC_{kl}B_j} = c_{kl}$ là góc phẳng nhị diện cạnh $A_kA_l$, do đó $\alpha_{ij} + c_{kl} = \pi$, $\sin c_{kl} = \sin \alpha_{ij}$ (trên hình vẽ biểu diễn $\widehat{B_3C_{12}B_4} = c_{12}$ là góc phẳng nhị diện cạnh $A_1A_2$; $\widehat{B_3OB_4} = \alpha_{34} = \pi - c_{12}$).

Với kí hiệu như trên, theo công thức hình chiếu ta có:

$$S_i = S_j\cos c_{kl} + S_k\cos c_{jl} + S_l\cos c_{jk}; \qquad \{i, j, k, l\} = \{1, 2, 3, 4\}$$

Cụ thể là: $S_1 = S_2\cos c_{34} + S_3\cos c_{24} + S_4\cos c_{23}$ và $3$ hệ thức tương tự. Cộng theo từng vế các đẳng thức này ta được:

$$S_1 + S_2 + S_3 + S_4 = \sum (S_i + S_j)\cos c_{kl} \qquad (\text{trong tổng này có tất cả } 6 \text{ số hạng})$$

Từ đó suy ra hệ thức sau: $\sum (S_i + S_j)\left(\cos c_{kl} - \dfrac{1}{3}\right) = 0$. Cụ thể là:

$$(S_1 + S_2)\left(\cos c_{34} - \frac{1}{3}\right) + (S_1 + S_3)\left(\cos c_{24} - \frac{1}{3}\right) + (S_1 + S_4)\left(\cos c_{23} - \frac{1}{3}\right)$$
$$+ (S_2 + S_3)\left(\cos c_{14} - \frac{1}{3}\right) + (S_2 + S_4)\left(\cos c_{13} - \frac{1}{3}\right) + (S_3 + S_4)\left(\cos c_{12} - \frac{1}{3}\right) = 0 \qquad (*)$$

Đẳng thức $(*)$ chứng tỏ rằng tồn tại một góc $\gamma \in \{c_{12}, c_{13}, c_{14}, c_{23}, c_{24}, c_{34}\}$ sao cho $\cos\gamma - \dfrac{1}{3} \ge 0$, hay là $\cos\gamma \ge \dfrac{1}{3}$ và do đó $\sin^2\gamma \le \dfrac{8}{9}$ hay $\sin\gamma \le \dfrac{2\sqrt{2}}{3}$, cũng tức là tồn tại (ít nhất) một góc $\alpha \in \{\alpha_{ij} = \widehat{B_iOB_j}\}$ sao cho $\sin\alpha \le \dfrac{2\sqrt{2}}{3}$. Đó là điều phải chứng minh.

*Nhận xét:* Từ $(*)$ suy ra trong bất kì tứ diện nào cũng tồn tại ít nhất một góc nhị diện $\le \gamma_0 = \arccos\dfrac{1}{3}$ và một góc nhị diện $\ge \gamma_0 = \arccos\dfrac{1}{3}$. Các bạn có lời giải gọn đến từ Hưng Yên, Hải Dương, Nam Định, Hòa Bình, Thừa Thiên – Huế, Đà Nẵng. — *NGUYỄN ĐĂNG PHẤT*

## Bài L1/327

*Một thanh đồng chất, tiết diện đều, chiều dài $AB = l$ có một phần $BC$ nằm ngang trên bàn như hình vẽ. Để giữ được thanh ở vị trí cân bằng, cần phải tác dụng lực $\vec{F}$ theo phương thẳng đứng vào đầu $A$ của thanh với các giá trị lớn nhất và nhỏ nhất của $F$ thỏa mãn điều kiện $\dfrac{F_{\max}}{F_{\min}} = 1{,}25$. Hãy xác định phần chiều dài $BC$ của thanh nằm trên bàn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/gbkt-l1-327.svg' | relative_url }}" alt="Hình vẽ Bài L1/327 — Thanh đồng chất AB nằm một phần BC trên bàn">
  <figcaption>Hình vẽ Bài L1/327</figcaption>
</figure>

**Lời giải.** Gọi chiều dài phần $BC$ nằm trên bàn là $x$. Lực tác dụng nhỏ nhất $F_{\min}$ vào thanh để thanh nằm cân bằng ứng với trường hợp thanh có điểm tựa là mép bàn. Chọn trục quay đi qua mép bàn $C$, khi đó điều kiện để thanh cân bằng là:

$$F_{\min}(l - x) + \frac{M}{l}(l - x)g\frac{l - x}{2} = \frac{x}{l}Mg\frac{x}{2} \qquad (1)$$

với $M$ là khối lượng của thanh, $\dfrac{M}{l}(l - x)$ là khối lượng phần $AC$. Lực tác dụng lớn nhất $F_{\max}$ ứng với trường hợp thanh tựa trên bàn ở đầu $B$ của nó, khi đó:

$$F_{\max} \cdot l = Mg\frac{l}{2} \qquad (2)$$

Từ (1), (2) và biết $\dfrac{F_{\max}}{F_{\min}} = 1{,}25$, tìm được $x = \dfrac{l}{6}$.

*Nhận xét:* Đông đảo bạn đọc ở Phú Thọ, Vĩnh Phúc, Hà Tây, Bắc Ninh, Bắc Giang, Bình Định, TP Hồ Chí Minh, Hà Tĩnh, Hưng Yên, Hải Dương, Thái Nguyên, Thanh Hóa, Hà Nội, Quảng Ngãi, Nghệ An, Quảng Trị, Gia Lai, Khánh Hòa, Hà Nam, Đắk Lắk, Thái Bình, Quảng Bình có lập luận đầy đủ và đúng. — *MAI ANH*

## Bài L2/327

*Một cốc đựng một hòn sỏi $A$ có khối lượng $m_A = 48\text{gam}$ và khối lượng riêng là $\rho_A = 2 \cdot 10^3\text{ kg/m}^3$. Thả cốc vào một bình đựng chất lỏng $B$ có khối lượng riêng $\rho_B = 800\text{ kg/m}^3$ thì thấy độ cao của chất lỏng trong bình là $H = 20\text{cm}$ (hình 1). Lấy hòn sỏi $A$ ra khỏi cốc rồi thả nó vào bình chất lỏng (hình 2) thì thấy độ cao của chất lỏng trong bình bây giờ là $h$. Hãy xác định $h$, biết rằng bình đựng chất lỏng có dạng hình trụ, với đáy có diện tích $S = 40\text{cm}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/331/figures/gbkt-l2-327.svg' | relative_url }}" alt="Hình vẽ Bài L2/327 — Bình chất lỏng trước (Hình 1) và sau (Hình 2) khi thả hòn sỏi A">
  <figcaption>Hình 1 và Hình 2 (Bài L2/327)</figcaption>
</figure>

**Lời giải.** Ở hình 1 ta có lực đẩy Ác-si-mét lên cốc có sỏi là:

$$F_A = \rho_B v_1 g \qquad (1)$$

với $v_1$ là thể tích khối nước bị chiếm chỗ. Vì cốc nổi nên:

$$F_A = P_{\text{cốc}} + P_{\text{sỏi}} \qquad (2)$$
$$SH = V_{\text{lỏng}} + v_1 \qquad (3)$$

Ở hình 2 ta có:

$$F'_A = \rho_B v_2 g = P_{\text{cốc}} \qquad (4)$$
$$Sh = V_{\text{lỏng}} + v_2 + V_{\text{sỏi}} \quad \text{với } V_{\text{sỏi}} = \frac{m_A}{\rho_A} \qquad (5)$$

Từ (1), (2), (3), (4) và (5) tìm được:

$$h = H - \frac{m_A}{S}\left(\frac{1}{\rho_B} - \frac{1}{\rho_A}\right) \approx 0{,}191\text{ m} = 19{,}1\text{ cm}$$

*(Ghi chú: bản in ghi nhầm $\approx 9{,}1\text{ cm}$, giá trị đúng ứng với $0{,}191\text{ m}$ là $19{,}1\text{ cm}$.)*

*Nhận xét:* Các bạn có lời giải đầy đủ và đáp số đúng đến từ Bà Rịa – Vũng Tàu, Vĩnh Phúc, Bắc Ninh, Hải Dương, Thái Nguyên, Đồng Tháp, Hưng Yên, Bình Định, Đắk Lắk, TP Hồ Chí Minh, Tiền Giang, Hà Nam, Đà Nẵng, Hà Tĩnh, Thanh Hóa, Nghệ An, Quảng Ngãi, Quảng Nam, Phú Thọ. — *MAI ANH*
