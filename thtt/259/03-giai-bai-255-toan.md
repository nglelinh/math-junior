---
layout: thtt_article
title: "Giải các bài Toán số 255 (T1/255 – T10/255)"
slug: "03-giai-bai-255-toan"
section: "Giải bài kì trước"
issue: 259
month: 1
year: 1999
magazine_pages: "4–10"
lang: vi
permalink: /thtt/259/03-giai-bai-255-toan/
---

## Bài T1/255

*Tìm các chữ số $a, b, c, d$ biết rằng $\overline{abcd1998}$ chia hết cho $1997$.*

### Lời giải

**Cách 1** (của *Nguyễn Tuấn Dương*, 9A, Nguyễn Trãi, **Hải Dương**):

Đặt $\overline{abcd} = A$ ($1000 \le A \le 9999$). Theo đầu bài ta có:

$$(10^4 A + 1998) \vdots 1997 \iff (15A + 1) \vdots 1997 \tag{1}$$

$$\iff 133(15A + 1) \vdots 1997 \quad (\text{vì } (133; 1997) = 1)$$

$$\iff (2A - 133) \vdots 1997 \iff 7(2A - 133) \vdots 1997 \quad (\text{vì } (7; 1997) = 1). \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $(A + 932) \vdots 1997$. Do $1000 \le A \le 9999$ nên $A \in \{1065,\; 3062,\; 5059,\; 7056,\; 9053\}$.

**Cách 2** (của *Trần Thu Huế*, 9H, Lê Hồng Phong, **Yên Bái**):

Đặt $\overline{abcd} = A$ ($1000 \le A \le 9999$). Theo đầu bài ta có:

$$(10^4 A + 1998) \vdots 1997 \iff (15A + 1) \vdots 1997 \iff 15A = 1997B + 1996$$

$$\iff 2B + 1 = 15A - 1995B - 1995 \iff (2B + 1) \vdots 15 \iff B \equiv 7 \pmod{15} \iff B = 15k + 7.$$

Vì $1000 \le A \le 9999$ nên $6 \le B \le 74$, suy ra $0 \le k \le 4$. Thay $k = 0, 1, 2, 3, 4$ ta có $5$ số thỏa mãn đề bài:

$$\overline{abcd} \in \{1065,\; 3062,\; 5059,\; 7056,\; 9053\}.$$

*Nhận xét:* Có trên 400 bạn gửi lời giải tới, hầu hết là đúng (nhiều bạn từ Sơn La, Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Phòng, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, Khánh Hòa, Cao Lãnh, An Giang có lời giải tốt).

<div class="thtt-author">TỐ NGUYÊN</div>

## Bài T2/255

*Giải phương trình:*

$$\left(\sqrt{x^2 + 1} - x\right)^5 + \left(\sqrt{x^2 + 1} + x\right)^5 = 123.$$

### Lời giải

Đặt $\sqrt{x^2 + 1} - x = a$, $\sqrt{x^2 + 1} + x = b$. Khi đó $a + b = 2\sqrt{x^2 + 1}$ và $ab = 1$. Vì thế:

$$a^5 + b^5 - 123 = (a^3 + b^3)(a^2 + b^2) - (a + b) - 123$$

$$= \left[(a + b)^3 - 3(a + b)\right]\left[(a + b)^2 - 2\right] - (a + b) - 123 = (a + b)^5 - 5(a + b)^3 + 5(a + b) - 123$$

$$= (a + b - 3)\left[(a + b)^4 + 3(a + b)^3 + 4(a + b)^2 + 12(a + b) + 41\right]$$

$$= \left(2\sqrt{x^2 + 1} - 3\right)\left[16(x^2 + 1)^2 + 24\sqrt{x^2 + 1}(x^2 + 1) + 16(x^2 + 1) + 24\sqrt{x^2 + 1} + 41\right].$$

Suy ra phương trình đã cho tương đương với:

$$2\sqrt{x^2 + 1} - 3 = 0 \iff x^2 + 1 = \frac{9}{4} \iff x = \pm\frac{\sqrt{5}}{2}.$$

*Nhận xét:* 1) Có 150 bạn gửi lời giải; đa số đặt $t = \sqrt{x^2 + 1} - x$ ra $t^5 + \frac{1}{t^5} = 123 \iff t_{1,2} = \sqrt[5]{\frac{123 \pm 55\sqrt{5}}{2}}$ nhưng không nhận ra $\frac{123 \pm 55\sqrt{5}}{2} = \left(\frac{3 \pm \sqrt{5}}{2}\right)^5$ nên chưa rút gọn được nghiệm. 2) Không ít bạn giải sai vì chỉ xét nghiệm nguyên.

<div class="thtt-author">NGUYỄN KHẮC MINH</div>

## Bài T3/255

*Cho $a, b, c > 0$. Chứng minh rằng:*

$$\frac{5b^3 - a^3}{ab + 3b^2} + \frac{5c^3 - b^3}{bc + 3c^2} + \frac{5a^3 - c^3}{ca + 3a^2} \le a + b + c. \tag{*}$$

### Lời giải

Do $a, b > 0$ nên $a^3 + b^3 = (a + b)(a^2 + b^2 - ab) \ge (a + b)(2ab - ab) = (a + b)ab$, suy ra:

$$a^3 - 5b^3 \ge ab(a + b) - 6b^3 = b(a^2 + ab - 6b^2) = b(a + 3b)(a - 2b)$$

$$\implies 5b^3 - a^3 \le (ab + 3b^2)(2b - a) \implies \frac{5b^3 - a^3}{ab + 3b^2} \le 2b - a. \tag{1}$$

Tương tự ta có:

$$\frac{5c^3 - b^3}{bc + 3c^2} \le 2c - b \tag{2}$$

$$\frac{5a^3 - c^3}{ca + 3a^2} \le 2a - c. \tag{3}$$

Cộng từng vế của $(1), (2), (3)$ ta nhận được điều phải chứng minh. Bất đẳng thức $(*)$ trở thành đẳng thức khi và chỉ khi $a = b = c$.

*Nhận xét:* Bạn đọc nhỏ tuổi nhất tham gia giải tốt là *Vũ Hồng Sơn*, $6\text{A}_1$, THCS Lê Quý Đôn, **Hải Dương**.

<div class="thtt-author">LÊ THỐNG NHẤT</div>

## Bài T4/255

*Kí hiệu $S_A, S_B, S_C$ tương ứng là diện tích của các thất giác đều $A_1A_2A_3A_4A_5A_6A_7$, $B_1B_2B_3B_4B_5B_6B_7$, $C_1C_2C_3C_4C_5C_6C_7$. Giả sử $A_1A_2 = B_1B_3 = C_1C_4$. Chứng minh rằng:*

$$\frac{S_A}{2} < S_B + S_C < S_A.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-t4-255.svg' | relative_url }}" alt="Thất giác đều A1..A7 nội tiếp đường tròn">
  <figcaption>Thất giác đều $A_1A_2A_3A_4A_5A_6A_7$ nội tiếp đường tròn với $a = A_1A_2$, $b = A_1A_3$, $c = A_1A_4$</figcaption>
</figure>

### Lời giải

Đặt $A_1A_2 = a$, $A_1A_3 = b$, $A_1A_4 = c$. Vì $A_1A_2A_3A_4A_5A_6A_7$ là thất giác đều nên trong tứ giác nội tiếp $A_1A_3A_4A_5$ ta có $A_3A_4 = A_4A_5 = a$, $A_1A_3 = A_3A_5 = b$, $A_1A_4 = A_1A_5 = c$.

Áp dụng định lí Ptôlêmê cho tứ giác nội tiếp $A_1A_3A_4A_5$ ta có:

$$A_1A_4 \cdot A_3A_5 = A_1A_3 \cdot A_4A_5 + A_3A_4 \cdot A_1A_5 \iff ab + ac = bc \implies \frac{a}{b} + \frac{a}{c} = 1.$$

Vì $\triangle A_1A_2A_3 \sim \triangle B_1B_2B_3$ nên $\dfrac{B_1B_2}{B_1B_3} = \dfrac{A_1A_2}{A_1A_3} \implies B_1B_2 = \dfrac{a^2}{b}$. Tương tự ta có $C_1C_2 = \dfrac{a^2}{c}$.

Mặt khác các thất giác đều đồng dạng với nhau, nên:

$$\frac{S_B + S_C}{S_A} = \left(\frac{a}{b}\right)^2 + \left(\frac{a}{c}\right)^2.$$

Do $\dfrac{1}{2} = \dfrac{1}{2}\left(\dfrac{a}{b} + \dfrac{a}{c}\right)^2 \le \left(\dfrac{a}{b}\right)^2 + \left(\dfrac{a}{c}\right)^2 = \left(\dfrac{a}{b} + \dfrac{a}{c}\right)^2 - \dfrac{2a^2}{bc} = 1 - \dfrac{2a^2}{bc} < 1$, và để ý rằng $b \neq c$ nên:

$$\frac{1}{2} < \frac{S_B + S_C}{S_A} < 1 \iff \frac{S_A}{2} < S_B + S_C < S_A.$$

<div class="thtt-author">VKT</div>

## Bài T5/255

*Trên mặt phẳng cho hai hình bình hành $A_1A_3A_5A_7$ và $A_2A_4A_6A_8$ có chung tâm $O$. Các cạnh của hình bình hành $A_2A_4A_6A_8$ cắt các tia $OA_1, OA_3, OA_5, OA_7$ lần lượt tại $F_1, F_3, F_5, F_7$. Các cạnh của hình bình hành $A_1A_3A_5A_7$ cắt các tia $OA_2, OA_4, OA_6, OA_8$ lần lượt tại $F_2, F_4, F_6, F_8$. Với mỗi $k = 1, 2, \ldots, 8$ đặt $\lambda_k = \dfrac{OF_k}{OA_k}$. Chứng minh rằng tồn tại $k \in \{1, 2, \ldots, 8\}$ để $\lambda_k \ge \dfrac{1}{\sqrt{2}}$.*

### Nhận xét & Bổ sung giả thiết

Trong số các bạn gửi bài về chỉ có $2$ bạn giải đúng. Bạn *Nguyễn Hoàng Thạch* (9C, THCS Ngọc Lâm, Gia Lâm, **Hà Nội**) chỉ ra phản ví dụ: khi hai hình chữ nhật đồng tâm cắt nhau dạng hình chữ thập thì có thể xảy ra $\dfrac{OF_k}{OA_k} < \dfrac{1}{\sqrt{2}}$ với mọi $k \in \{1, 2, \ldots, 8\}$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-t5-255-h1.svg' | relative_url }}" alt="Hình 1 Bài T5/255: Phản ví dụ hai hình bình hành đồng tâm">
  <figcaption>Hình 1: Cách dựng phản ví dụ hai hình bình hành đồng tâm $O$ có $\lambda_k < 1/\sqrt{2}$ với mọi $k$</figcaption>
</figure>

Để tránh trường hợp như hình 1, ta bổ sung giả thiết: *"cho không có cạnh nào của hình bình hành này cắt $2$ cạnh đối của hình bình hành kia"*.

### Lời giải (theo *Phạm Đức Hiệp*, 9T, THCS Chu Văn An, **Hải Phòng**)

- **Trường hợp a):** Nếu tồn tại $1$ đỉnh (chẳng hạn $A_1$) của hình bình hành này nằm trong hoặc trên cạnh của hình bình hành kia thì $\dfrac{OF_1}{OA_1} \ge 1 > \dfrac{1}{\sqrt{2}}$.
- **Trường hợp b):** Mọi đỉnh của hình bình hành này đều nằm ngoài hình bình hành kia, nên mỗi cạnh của hình bình hành này cắt $2$ cạnh kề nhau của hình bình hành kia.

**Nhận xét 1 (h.2):** Cho $\triangle ABC$ với trung tuyến $BO$, $M$ là trung điểm $BO$. Đường thẳng qua $M$ cắt $BA$ tại $F$ và $BC$ tại $E$ thì:

$$\frac{BA}{BF} + \frac{BC}{BE} = 4. \tag{1}$$

*(Kẻ $AI \parallel EF$, $CJ \parallel EF$ cắt tia $BO$ tại $I, J \implies \frac{BA}{BF} + \frac{BC}{BE} = \frac{BI + BJ}{BM} = \frac{2BO}{BM} = 4$.)*

**Nhận xét 2 (h.2):** Cho hình bình hành $ABCD$ tâm $O$; $M, N$ là trung điểm $BO, AO$. Lấy $F \in AB$, tia $FM$ cắt $BC$ tại $E$, tia $FN$ cắt $AD$ tại $K$ thì $BE + AK \ge BC$.

*(Từ $(1)$ có $\frac{BA}{BF} + \frac{BC}{BE} = 4$ và $\frac{AB}{AF} + \frac{AD}{AK} = 4$. Cộng lại và dùng $\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x+y}$ ta được $8 \ge \frac{4AB}{BF+AF} + \frac{4BC}{BE+AK} \implies BE + AK \ge BC$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-t5-255-h2.svg' | relative_url }}" alt="Hình 2 Bài T5/255: Hình bình hành ABCD và hai nhận xét bổ trợ">
  <figcaption>Hình 2: Hình bình hành $ABCD$ tâm $O$ minh họa Nhận xét 1 và Nhận xét 2</figcaption>
</figure>

**Chứng minh bài toán (h.3):** Giả sử $A_2$ nằm bên trong $\angle A_1OA_3$, tia $OA_2$ cắt $A_1A_3$ tại $F_2$; $A_4A_8$ đi qua $O$ cắt $A_3A_5$ tại $F_4$, cắt $A_1A_7$ tại $F_8$. Gọi $M, N$ là trung điểm $OA_3, OA_1$. Từ Nhận xét 2, một trong hai tia $F_2M$, $F_2N$ phải cắt đoạn $F_4F_8$; không mất tổng quát coi $F_2M$ cắt $OF_4$ tại $D$ ($OF_4 \ge OD$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-t5-255-h3.svg' | relative_url }}" alt="Hình 3 Bài T5/255: Sơ đồ chứng minh phản chứng">
  <figcaption>Hình 3: Sơ đồ chứng minh tồn tại $k$ sao cho $OF_k / OA_k \ge 1/\sqrt{2}$</figcaption>
</figure>

Nếu $\dfrac{OF_k}{OA_k} < \dfrac{1}{\sqrt{2}}$ với mọi $k$, lấy $P \in A_2F_2$, $Q \in A_3F_3$ sao cho $\dfrac{OF_2}{OP} = \dfrac{OQ}{OA_3} = \dfrac{1}{\sqrt{2}}$. Tia $PQ$ cắt $OA_4$ tại $R$ với $OR > OA_4$. Thay $OA_3 = 2OM$ được $\dfrac{OM}{OQ} = \dfrac{1}{\sqrt{2}}$, suy ra $PQ \parallel MF_2$ nên $\dfrac{OD}{OR} = \dfrac{OM}{OQ} = \dfrac{1}{\sqrt{2}} > \dfrac{OF_4}{OA_4}$. Kết hợp $OF_4 \ge OD$ cho $OA_4 > OR \cdot \dfrac{OF_4}{OD} \ge OR$, mâu thuẫn. Vậy tồn tại $k$ để $\dfrac{OF_k}{OA_k} \ge \dfrac{1}{\sqrt{2}}$.

<div class="thtt-author">VIỆT HẢI</div>

## Bài T6/255

*Dãy số $\{a_n\}_{n=1}^{\infty}$ được xác định như sau: $a_1 = 1964$, $a_2 = 96$, $a_{n+2} = 30a_{n+1}^2 - 75a_{n+1}a_n - 1944a_n$ ($n \ge 1$). Chứng minh rằng không có số hạng nào của dãy là tổng các lũy thừa bậc bảy của ba số nguyên.*

### Lời giải

Với $x$ nguyên tùy ý, theo định lí Fecma $x^{29} - x \equiv 0 \pmod{29}$. Chú ý $x^{29} - x = x(x^7 - 1)(x^7 + 1)(x^{14} + 1)$ và $145 = 5 \cdot 29$, suy ra $x^7 \equiv a \pmod{29}$ với $a \in \{0, \pm 1, \pm 12\}$. Do đó với $x, y, z \in \mathbb{Z}$:

$$x^7 + y^7 + z^7 \equiv b \pmod{29}, \quad b \in \{0, \pm 1, \pm 2, \pm 3, \pm 4, \pm 5, \pm 6, \pm 10, \pm 11, \pm 12, \pm 13, \pm 14\}.$$

Xét dãy $\{a_n\}$ theo mod $29$: $a_1 \equiv -8$, $a_2 \equiv 9$, $a_3 \equiv 8$, $a_4 \equiv -9$, $a_5 \equiv -8$, $a_6 \equiv 9, \ldots$ (tuần hoàn chu kì $4$, chỉ nhận các giá trị $\pm 8, \pm 9 \pmod{29}$, không nằm trong tập các giá trị của $b$). Suy ra đpcm.

<div class="thtt-author">NGUYỄN MINH ĐỨC</div>

## Bài T7/255

*Cho các số nguyên dương $l, m$ và đa thức $P(x) = a_0 x^{m+1} + a_1 x^m + \cdots + a_m x$ ($a_0 \neq 0$). Lập dãy số $v_n = \sum_{k=0}^{ln} P\left(\frac{1}{n+k}\right)$ ($n = 1, 2, \ldots$). Hãy tìm $\lim_{n\to\infty} v_n$.*

### Lời giải (của *Đỗ Quang Dương*, 12T, Hoàng Văn Thụ, **Hòa Bình**)

Ta có:

$$v_n = a_0 \sum_{k=0}^{ln} \left(\frac{1}{n+k}\right)^{m+1} + \cdots + a_{m+1-i}\sum_{k=0}^{ln}\left(\frac{1}{n+k}\right)^i + \cdots + a_m \sum_{k=0}^{ln}\frac{1}{n+k}. \tag{1}$$

Với $i \ge 2$: $0 \le \sum_{k=0}^{ln} \left(\frac{1}{n+k}\right)^i \le \frac{ln + 1}{n^i} \to 0$ khi $n \to \infty$.

Với $i = 1$:

$$S_n = \sum_{k=0}^{ln} \frac{1}{n+k} = \frac{1}{n} + \sum_{k=1}^{ln} \left(\frac{1}{1 + \frac{k}{n}}\right)\frac{1}{n} \xrightarrow{n\to\infty} \int_0^l \frac{dx}{1 + x} = \ln(1 + l).$$

Từ đó suy ra $\lim_{n\to\infty} v_n = a_m \ln(1 + l)$.

<div class="thtt-author">ĐẶNG HÙNG THẮNG</div>

## Bài T8/255

*Cho đa thức $f(x) = ax^4 + bx^3 + cx^2 + dx + e$ thỏa mãn $|f(x)| \le 1$ khi $|x| \le 1$. Chứng minh rằng với mọi $M > 1$ thì:*

$$|f(x)| \le \frac{32}{3} M^4 - \frac{32}{3} M^2 + 1 \quad \text{khi } |x| \le M.$$

### Lời giải

Ta có $|f(-1)| \le 1$, $|f(-1/2)| \le 1$, $|f(0)| \le 1$, $|f(1/2)| \le 1$, $|f(1)| \le 1$. Xét $1 < x < M$ (hoặc $1 < |x| \le M$). Áp dụng công thức nội suy Lagrăng tại $5$ nút $-1, -\frac{1}{2}, 0, \frac{1}{2}, 1$:

$$f(x) = \frac{2}{3} f(1)(x^2 + x)\left(x^2 - \frac{1}{4}\right) - \frac{8}{3} f\left(\frac{1}{2}\right)\left(x^2 + \frac{1}{2}x\right)(x^2 - 1) + 4f(0)(x^2 - 1)\left(x^2 - \frac{1}{4}\right)$$

$$- \frac{8}{3} f\left(-\frac{1}{2}\right)(x^2 - 1)\left(x^2 - \frac{1}{2}x\right) + \frac{2}{3} f(-1)(x^2 - x)\left(x^2 - \frac{1}{4}\right).$$

Lấy trị tuyệt đối từng số hạng (với $x > 1$, các thừa số $x^2 - 1, x^2 - \frac{1}{4}, x^2 \pm x, x^2 \pm \frac{1}{2}x$ đều dương) và dùng $|f(x_i)| \le 1$:

$$|f(x)| \le \frac{2}{3}(x^2+x)\left(x^2-\frac{1}{4}\right) + \frac{8}{3}\left(x^2+\frac{1}{2}x\right)(x^2-1) + 4(x^2-1)\left(x^2-\frac{1}{4}\right) + \frac{8}{3}(x^2-1)\left(x^2-\frac{1}{2}x\right) + \frac{2}{3}(x^2-x)\left(x^2-\frac{1}{4}\right)$$

$$= \frac{32}{3}x^4 - \frac{32}{3}x^2 + 1 \le \frac{32}{3}M^4 - \frac{32}{3}M^2 + 1.$$

Khi $|x| \le 1$ thì $|f(x)| \le 1 < \frac{32}{3}M^4 - \frac{32}{3}M^2 + 1$. Bài toán được chứng minh.

<div class="thtt-author">NGUYỄN VĂN MẬU</div>

## Bài T9/255

*Trong hệ tọa độ trực chuẩn $Oxy$, cho hai điểm $A$, $B$ trên $Ox$ với các hoành độ tương ứng $a$, $b$ sao cho $0 < a < b$. Một điểm $P$ di động trên đường thẳng $Oy$. Đường thẳng vuông góc với $Ox$ tại $A$ cắt đường thẳng $BP$ tại điểm $M$. Gọi $Q$, $Q'$ là các tiếp điểm của các tiếp tuyến kẻ từ $B$ tới đường tròn tâm $P$ bán kính $PM$. Tìm tập hợp các điểm $Q$ và $Q'$.*

### Lời giải 1 (dựa theo *Nguyễn Tuấn Châu*, 10A Toán, ĐHKHTN–ĐHQG **Hà Nội**)

Gọi $N$ là hình chiếu vuông góc của $Q$ trên trục $x'Ox$, dễ thấy hai tam giác vuông $OQN$ và $PBQ$ đồng dạng (vì có $\angle NOQ = \angle BOQ = \angle BPQ$ do $4$ điểm $O, P, Q, B$ cùng thuộc đường tròn đường kính $BP$). Từ đó ta được:

$$\frac{NQ}{ON} = \frac{QB}{PQ}. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-t9-255.svg' | relative_url }}" alt="Hình vẽ Bài T9/255: Quỹ tích tiếp điểm Q và Q'">
  <figcaption>Hình vẽ Bài T9/255: Quỹ tích các tiếp điểm $Q, Q'$ là hai đường thẳng $\Delta, \Delta'$ qua $O$</figcaption>
</figure>

Mặt khác, $PQ = PM \; (= R)$, $\dfrac{PM}{PB} = \dfrac{OA}{OB} = \dfrac{a}{b}$ hay $PB = \dfrac{b}{a} R$, và $QB^2 = BP^2 - PQ^2 = \dfrac{b^2 - a^2}{a^2} R^2$, hay:

$$\frac{QB^2}{PQ^2} = \frac{b^2 - a^2}{a^2}. \tag{2}$$

Với $\overline{ON} = x$, $\overline{NQ} = y$, từ $(1)$ và $(2)$ suy ra phương trình quỹ tích của $Q$ và $Q'$:

$$\frac{y^2}{x^2} = \frac{b^2 - a^2}{a^2} \iff y = \pm \frac{\sqrt{b^2 - a^2}}{a} x. \tag{3}$$

**Kết luận:** Quỹ tích các tiếp điểm $Q$ và $Q'$ là hai đường thẳng $\Delta$ và $\Delta'$ đi qua $O$ có phương trình $(3)$, nhận hai trục $x'Ox$ và $y'Oy$ làm các đường phân giác và hợp với trục $x'Ox$ góc $\pm\varphi = \pm\arccos\dfrac{a}{b}$.

### Lời giải 2 (dựa theo *Đỗ Tuyết Nhung*, 12A, PTTH Hà Nội – Amsterdam, **Hà Nội**)

Năm điểm $O, B, P, Q, Q'$ cùng thuộc đường tròn đường kính $BP$, nên bằng góc có hướng giữa hai đường thẳng:

$$(Ox, OQ) = (PB, PQ) = \varphi \pmod{\pi}, \qquad \cos\varphi = \frac{PQ}{BP} = \frac{OA}{OB} = \frac{a}{b}.$$

Suy ra $Q \in \Delta$ cố định qua $O$ hợp với $Ox$ góc $\varphi = \arccos\dfrac{a}{b}$, và $Q' \in \Delta'$ qua $O$ hợp với $Ox$ góc $\varphi' = \pi - \varphi = \arccos\left(-\dfrac{a}{b}\right)$ (bạn đọc tự bổ sung phần đảo).

<div class="thtt-author">NGUYỄN ĐĂNG PHÁT</div>

## Bài T10/255

*Cho tứ diện đều $ABCD$. Hãy tìm trên các mặt phẳng $(BCD)$, $(CDA)$, $(DAB)$, $(ABC)$ các điểm $X, Y, Z, T$ sao cho tổng độ dài các cạnh của tứ diện $XYZT$ nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/259/figures/fig-t10-255.svg' | relative_url }}" alt="Tứ diện đều ABCD tâm O và các hình chiếu H, I, J, K">
  <figcaption>Hình vẽ Bài T10/255: Tứ diện đều $ABCD$ tâm $O$ và hình chiếu $H, I, J, K$ trên bốn mặt</figcaption>
</figure>

### Lời giải

Gọi $O$ là tâm tứ diện đều $ABCD$, và $H, I, J, K$ là hình chiếu của $O$ trên $(BCD), (CDA), (DAB), (ABC)$. Vì $ABCD$ đều nên:

$$\left(\frac{\overrightarrow{HI}}{HI} + \frac{\overrightarrow{HJ}}{HJ} + \frac{\overrightarrow{HK}}{HK}\right) \perp (BCD), \qquad \left(\frac{\overrightarrow{IJ}}{IJ} + \frac{\overrightarrow{IK}}{IK} + \frac{\overrightarrow{IH}}{IH}\right) \perp (CDA),$$

$$\left(\frac{\overrightarrow{JK}}{JK} + \frac{\overrightarrow{JH}}{JH} + \frac{\overrightarrow{JI}}{JI}\right) \perp (DAB), \qquad \left(\frac{\overrightarrow{KH}}{KH} + \frac{\overrightarrow{KI}}{KI} + \frac{\overrightarrow{KJ}}{KJ}\right) \perp (ABC). \tag{*}$$

Với $X, Y, Z, T$ bất kì thuộc bốn mặt phẳng tương ứng, ta có:

$$XY + XZ + XT + ZT + TY + YZ \ge \frac{\overrightarrow{XY}\cdot\overrightarrow{HI}}{HI} + \frac{\overrightarrow{XZ}\cdot\overrightarrow{HJ}}{HJ} + \frac{\overrightarrow{XT}\cdot\overrightarrow{HK}}{HK} + \frac{\overrightarrow{ZT}\cdot\overrightarrow{JK}}{JK} + \frac{\overrightarrow{TY}\cdot\overrightarrow{KI}}{KI} + \frac{\overrightarrow{YZ}\cdot\overrightarrow{IJ}}{IJ}.$$

Phân tích $\overrightarrow{XY} = \overrightarrow{XH} + \overrightarrow{HI} + \overrightarrow{IY}$ (và tương tự cho $5$ vectơ còn lại), nhờ quan hệ vuông góc $(*)$ ta thu được:

$$XY + XZ + XT + ZT + TY + YZ \ge HI + HJ + HK + JK + KI + IJ. \tag{1}$$

Đẳng thức xảy ra ở $(1)$ khi và chỉ khi tồn tại $\alpha, \beta, \gamma, \delta > 0$ sao cho $\overrightarrow{XY} = \alpha\overrightarrow{HI}$, $\overrightarrow{YZ} = \beta\overrightarrow{IJ}$, $\overrightarrow{ZT} = \gamma\overrightarrow{JK}$, $\overrightarrow{TX} = \delta\overrightarrow{KH}$. Từ $\overrightarrow{HI} + \overrightarrow{IJ} + \overrightarrow{JK} + \overrightarrow{KH} = \vec{0}$ và tính không đồng phẳng suy ra $\alpha = \beta = \gamma = \delta = 1$, nên $\overrightarrow{HX} = \overrightarrow{IY} = \overrightarrow{JZ} = \overrightarrow{KT} = \vec{a}$. Nếu $\vec{a} \neq \vec{0}$ thì $\vec{a} \parallel \overrightarrow{CD}$ và $\vec{a} \parallel \overrightarrow{DB}$ (mâu thuẫn), do đó $\vec{a} = \vec{0}$ hay $X \equiv H,\; Y \equiv I,\; Z \equiv J,\; T \equiv K$.

**Kết luận:** Tổng độ dài các cạnh của tứ diện $XYZT$ nhỏ nhất khi và chỉ khi $X, Y, Z, T$ trùng với $H, I, J, K$.

*(Ngoài ra có thể giải bằng hai bổ đề hình học không gian hoặc phương pháp tọa độ.)*

<div class="thtt-author">NGUYỄN MINH HÀ</div>
