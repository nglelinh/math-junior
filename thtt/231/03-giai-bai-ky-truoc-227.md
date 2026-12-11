---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/227 – Bài T10/227 và L1/227 – L2/227)"
slug: "03-giai-bai-ky-truoc-227"
section: "Giải bài kì trước"
author: "Tố Nguyên, Đặng Viễn, Đặng Hùng Thắng, Vũ Kim Thủy, Nguyễn Khắc Minh, Nguyễn Văn Mậu, Nguyễn Đăng Phát, Mai Anh"
issue: 231
month: "09"
year: 1996
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/231/03-giai-bai-ky-truoc-227/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/227

**Đề bài.** Giải phương trình nghiệm nguyên:
$$x^3 - x^2 y + 3x - 2y - 5 = 0.$$

**Lời giải** *(của Lê Hoàng Anh, 9T, NK Đông Sơn, Thanh Hóa)*.

Ta có:
$$x^3 - x^2 y + 3x - 2y - 5 = 0 \tag{1}$$
$$\iff y = x + \frac{x - 5}{x^2 + 2}. \tag{2}$$

Vì $x, y \in \mathbb{Z}$ nên suy ra $(x - 5) \;\vdots\; (x^2 + 2)$.
Hay $(x - 5)(x + 5) \;\vdots\; (x^2 + 2)$, tức là $(x^2 + 2 - 27) \;\vdots\; (x^2 + 2)$.
Suy ra $27 \;\vdots\; (x^2 + 2)$.

Do $x \in \mathbb{Z},\; x^2 + 2 \ge 2$ nên $x^2 + 2$ có thể nhận các giá trị là ước của $27$ như sau: $3,\; 9,\; 27$.

- Nếu $x^2 + 2 = 3 \Rightarrow x = \pm 1$:
  - Với $x = 1$ từ $(2)$ suy ra $y \notin \mathbb{Z}$ (loại).
  - Với $x = -1$ từ $(2)$ suy ra $y = -3$.
- Nếu $x^2 + 2 = 9 \Rightarrow x^2 = 7$ (loại).
- Nếu $x^2 + 2 = 27 \Rightarrow x = \pm 5$:
  - Với $x = 5$ từ $(2)$ suy ra $y = 5$.
  - Với $x = -5$ từ $(2)$ suy ra $y \notin \mathbb{Z}$ (loại).

Vậy phương trình $(1)$ có các cặp nghiệm nguyên là:
$$(x, y) = (-1, -3);\quad (5, 5).$$

**Nhận xét.** Đa số các bạn giải thiếu nghiệm. Các bạn có lời giải tốt tiêu biểu: Phạm Tuấn Anh (Bắc Thái), Hoàng Tùng (Hà Bắc), Hoàng Phương Đông (Lào Cai), Bùi Đức Giang (Hà Tây), Nguyễn Lan Anh, Bùi Viết Lộc (Hà Nội), Cao Xuân Hòa (Hải Phòng), Lê Đình Hùng (Thanh Hóa), Trần Nguyên Thọ (Hà Tĩnh), Lê Trung Kiên (Thừa Thiên – Huế). — *Tố Nguyên*

---

## Bài T2/227

**Đề bài.** Giải phương trình:
$$4x^4 + 2x^3 - 8x^2 + 3x + 9 = 0 \tag{*}$$

**Lời giải.** Ta có:
$$(*) \iff (x + 1)(4x^3 - 2x^2 - 6x + 9) = 0 \iff (x + 1)(2x + 3)(2x^2 - 4x + 3) = 0.$$
Vì nhân tử thứ ba của vế trái vô nghiệm (do $\Delta' = -2 < 0$, $\Delta = -8 < 0$; bản in ghi $\Delta = -4 < 0$), nên phương trình chỉ có hai nghiệm là:
$$x_1 = -1 \quad \text{và} \quad x_2 = -1{,}5.$$

**Nhận xét.** Có 175 bài giải, trong đó chỉ có 3 bài giải sai. Nhiều bạn giải theo cách khác như sau: do $0$ không phải là nghiệm nên có thể chia hai vế cho $x^2$ rồi biến đổi thành phương trình bậc hai đối với $t = 2x + \dfrac{3}{x}$, ... Nhiều bạn trên cả nước có lời giải tốt như: Mai Thu Thảo (Vĩnh Phú), Nguyễn Trần Ngọc Quang (Đồng Nai), Đinh Trung Thành (Quảng Ninh), Nguyễn Minh Kiên (Quảng Ngãi), Lâm Quang Minh (Minh Hải), Nguyễn Tùng (Hà Nội), Lê Thanh Trí (TP Hồ Chí Minh), Nguyễn Quốc Hưng (Bình Định)... — *Đặng Viễn*

---

## Bài T3/227

**Đề bài.** Cho hai tập hợp bằng nhau $\{x, y, z, t\} = \{1930, 1945, 1975, 1995\}$. Hãy tìm các giá trị $x, y, z, t$ để biểu thức
$$A = (x - y)^2 + (y - z)^2 + (z - t)^2 + (t - x)^2$$
đạt giá trị nhỏ nhất.

**Lời giải** *(dựa trên ý của bạn Lê Hồng Quang, 8A Bế Văn Đàn, Hà Nội)*.

Ta có:
$$A = 2(x^2 + y^2 + z^2 + t^2) - 2(x + z)(y + t).$$
Vì $x^2 + y^2 + z^2 + t^2$ là không đổi nên ta cần tìm giá trị lớn nhất của $B = (x + z)(y + t)$.

Đặt $a = x + z,\; b = y + t$. Ta có $a + b = x + y + z + t = 7845$ không đổi và:
$$4ab = (a + b)^2 - (a - b)^2 = (a + b)^2 - 4\left(\frac{a + b}{2} - a\right)^2 = 7845^2 - 4(a - 3922{,}5)^2.$$
Suy ra $ab$ lớn nhất khi $a$ gần $3922{,}5$ nhất, tức là $A$ nhỏ nhất khi $x + z$ gần $3922{,}5$ nhất.

Trong tập $\{1930, 1945, 1975, 1995\}$ có $6$ tập con $2$ phần tử. Trong số đó, tập con $\{1930, 1995\}$ và $\{1945, 1975\}$ có tổng gần $3922{,}5$ nhất.

Vậy $A$ nhỏ nhất $\Leftrightarrow \{x, z\} = \{1930, 1995\}$ hoặc $\{x, z\} = \{1945, 1975\}$. Thành thử có $8$ bộ $(x, y, z, t)$ để $A$ đạt giá trị nhỏ nhất. Đó là:
- $(1930, 1945, 1995, 1975),\; (1930, 1975, 1995, 1945)$,
- $(1995, 1945, 1930, 1975),\; (1995, 1975, 1930, 1945)$,
- $(1945, 1930, 1975, 1995),\; (1945, 1995, 1975, 1930)$,
- $(1975, 1930, 1945, 1995),\; (1975, 1995, 1945, 1930)$.

**Nhận xét.** Số bạn tham gia giải bài này không nhiều. Một số bạn có lời giải sai hoặc giải chưa đầy đủ, lí luận chưa chặt chẽ mặc dù có đáp số đúng. Lời giải tương đối tốt của các bạn: Lê Thế Thắng, Đào Phương Bắc, Bùi Viết Lộc (Hà Nội), Trần Tuấn Anh (Khánh Hòa), Đặng Hải Thanh (Thái Bình), Vương Trọng Nghĩa (Sóc Trăng), Lâm Thành Đạt (Bạc Liêu). — *Đặng Hùng Thắng*

---

## Bài T4/227

**Đề bài.** Gọi $I, G$ lần lượt là tâm đường tròn nội tiếp và trọng tâm của một tam giác có độ dài các cạnh lần lượt là $2, 3, 4$. Hãy tính độ dài đoạn $IG$.

**Lời giải sơ lược.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/figures/fig-01-t4-227.svg' | relative_url }}" alt="Hình vẽ Bài T4/227 — Tam giác ABC với phân giác AD, trung tuyến AM, tâm nội tiếp I và trọng tâm G">
  <figcaption>Hình minh họa Bài T4/227</figcaption>
</figure>

Xét tam giác $ABC$ có $AB = 2,\; BC = 3,\; CA = 4$. Gọi $AD$ và $AM$ là phân giác và trung tuyến của $\triangle ABC$. Ta có:
$$\frac{DB}{DC} = \frac{AB}{AC} = \frac{1}{2}.$$
Mà $BC = 3$ nên $BD = 1,\; DC = 2$.

Lại có:
$$\frac{ID}{IA} = \frac{CD}{CA} = \frac{1}{2} = \frac{GM}{GA} \implies IG \parallel DM \quad \text{và} \quad \frac{IG}{DM} = \frac{AG}{AM} = \frac{2}{3}.$$
Do đó:
$$IG = \frac{2}{3} DM = \frac{2}{3}(BM - BD) = \frac{2}{3}\left(\frac{3}{2} - 1\right) = \frac{1}{3}.$$
Vậy độ dài đoạn $IG$ là $\dfrac{1}{3}$.

**Nhận xét.** Đông đảo học sinh trên khắp các tỉnh thành (Quảng Ninh, Hải Phòng, Hải Hưng, Hà Tây, Hà Bắc, Vĩnh Phú, Bắc Thái, Hà Nội, Nam Hà, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Quảng Nam – Đà Nẵng, Quảng Ngãi, Bình Định, Khánh Hòa, Lâm Đồng, Đồng Nai, Bà Rịa – Vũng Tàu, TP Hồ Chí Minh, Tiền Giang, Minh Hải) đã gửi lời giải tốt, trong đó tiêu biểu có Nguyễn Đức Thọ (Quảng Ninh), Lê Anh Vinh, Bùi Viết Lộc, Lê Hồng Quang (Hà Nội), Nguyễn Xuân Trí (Bình Định), Phạm Minh Hùng (TP Hồ Chí Minh)... — *Vũ Kim Thủy*

---

## Bài T5/227

**Đề bài.** Cho hai đường tròn $(O; R)$ và $(O'; R')$ với $R' > R$ cắt nhau tại hai điểm $A, B$. Tia $OA$ cắt đường tròn $(O')$ tại điểm thứ hai $C$, tia $O'A$ cắt đường tròn $(O)$ tại điểm thứ hai $D$. Tia $BD$ cắt đường tròn ngoại tiếp tam giác $ADC$ tại điểm thứ hai $E$. Hãy so sánh $BC$ với $BE$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/figures/fig-02-t5-227.svg' | relative_url }}" alt="Hình vẽ Bài T5/227 — Hai đường tròn (O; R) và (O'; R') cắt nhau tại A, B">
  <figcaption>Hình minh họa Bài T5/227</figcaption>
</figure>

Nối các đường kính $AM, AN$ của $(O), (O')$. Ta có các tia $BM, BN$ cùng vuông góc với $BA$ nên $M, B, N$ thẳng hàng.

Tứ giác $MDCN$ nội tiếp (vì $D, C$ cùng nhìn $MN$ dưới một góc vuông) nên $\widehat{M_1} = \widehat{N_1}$ (tức $\widehat{DMN} = \widehat{CNM}$ — hay $\widehat{NMD} = \widehat{MNC}$... chú ý góc nội tiếp chắn cung $DC$ của $(MDCN)$ suy ra $\widehat{CMD} = \widehat{CND}$, mặt khác trong $(O)$ có $\widehat{DMN} = \widehat{DAB}$ và...). Cụ thể: $\widehat{M_1} = \widehat{B_1}$ và $\widehat{N_1} = \widehat{B_2}$ (góc nội tiếp $(O)$ hoặc $(O')$, cùng chắn cung $\overparen{AD}$ hoặc $\overparen{AC}$). Vậy:
$$\widehat{B_1} = \widehat{B_2}. \tag{1}$$

Gọi $P$ là giao điểm của các tia $MD, NC$. Do $\widehat{PDA} = \widehat{PCA} = 90^\circ$ nên tứ giác $PDAC$ nội tiếp và $PA$ là đường kính đường tròn ngoại tiếp $PDAC$, do đó cũng là đường kính đường tròn ngoại tiếp tam giác $ADC$.

Hơn nữa, trong tam giác $AMN$, các đường cao $AB, MD, NC$ đồng quy tại $P$, nên tia $BA$ đi qua $P$, và do đó chứa tâm $O''$ của đường tròn ngoại tiếp tam giác $ADC$. Vậy $BA$ là trục đối xứng của đường tròn $(O'')$, và kết hợp với $(1)$, ta có các tia $BC, BE$ đối xứng với nhau qua $BA$. Suy ra $D$ hoặc $E$ đối xứng với $C$ qua $BA$. Mà $R' \ne R$ nên không phải là $D$ mà là $E$ đối xứng với $C$ qua $BA$, hay $BC = BE$.

**Nhận xét.** Có 81 bài giải, tất cả đều giải đúng. Ngoài lời giải trên, các bạn còn nêu nhiều lời giải khác, chẳng hạn chứng minh tam giác $BEC$ cân đỉnh $B$ bằng cách chứng minh $EC \parallel MN$ (vì $\widehat{CEB} = \widehat{CAN} = \widehat{CBN} = \widehat{DBM}$, mà $\widehat{CEB}$ so le trong với $\widehat{DBM}$), do đó tam giác $BEC$ có $BA$ vừa là phân giác vừa là đường cao;... cũng có thể chứng minh $BD \cdot BE = BA \cdot BP$ vì đường tròn ngoại tiếp tam giác $ADC$ đi qua $P$, mà $BA \cdot BP = BM \cdot BN$ (vì hai tam giác $BMA, BPN$ đồng dạng), hơn nữa $BC \cdot BD = BM \cdot BN$ (vì hai tam giác $BMC, BDN$ đồng dạng), suy ra $BD \cdot BE = BC \cdot BD$ hay $BE = BC$, ... Nhiều bạn có lời giải tốt như Hà Minh Trâm (Vĩnh Phú), Ngô Nguyên Duy (Khánh Hòa), Đào Thế Vũ (Hà Nội), Phạm Tuấn Anh (Bắc Thái), Phạm Minh Hùng (TP Hồ Chí Minh), Nguyễn Quang Long (Bà Rịa – Vũng Tàu)... — *Đặng Viễn*

---

## Bài T6/227

**Đề bài.** Giải phương trình:
$$\frac{x^4 + 4}{x^2 - 2} - 5x = 0.$$

**Lời giải.**

*Cách 1.* Phương trình tương đương với:
$$x^4 - 5x^3 + 10x + 4 = 0 \quad (x \ne \pm\sqrt{2}).$$
Vì $x \ne 0$, chia hai vế cho $x^2$ ta được:
$$x^2 - 5x + \frac{10}{x} + \frac{4}{x^2} = 0 \iff \left(x - \frac{2}{x}\right)^2 - 5\left(x - \frac{2}{x}\right) + 4 = 0.$$
Đặt $y = x - \dfrac{2}{x} \Rightarrow y^2 - 5y + 4 = 0 \Rightarrow y_1 = 1,\; y_2 = 4$.

- Từ $x - \dfrac{2}{x} = 1 \Rightarrow x = -1$ hoặc $x = 2$.
- Từ $x - \dfrac{2}{x} = 4 \Rightarrow x = 2 \pm \sqrt{6}$.

*Đáp số:* Phương trình có 4 nghiệm: $-1,\; 2,\; 2 \pm \sqrt{6}$.

*Cách 2.* Phân tích thành nhân tử:
$$x^4 - 5x^3 + 10x + 4 = (x + 1)(x - 2)(x^2 - 4x - 2) = 0.$$
Từ đó tìm được 4 nghiệm như trên.

**Nhận xét.** Bài này được rất nhiều bạn gửi lời giải và giải đúng. Trong số các lời giải tốt có nhiều bạn ở PTCS như Bùi Viết Lộc, Khuất Minh Đức, Lê Thế Thắng (Hà Nội), Nguyễn Tiến Trung (Nghệ An), Bùi Đức Giang (Hà Tây), Trần Tuấn Anh (Khánh Hòa), Huỳnh Thị Thành Ngân (Quảng Ngãi)... — *Đặng Hùng Thắng*

---

## Bài T7/227

**Đề bài.** Cho dãy $\{a_n\}$ xác định như sau:
$$a_0 = \frac{2 - \sqrt{3}}{2}, \qquad a_{n+1} = a_n(4a_n^2 - 10a_n + 5)^2 \quad \forall n \ge 0.$$
Tìm số hạng tổng quát $a_n$.

**Lời giải** *(của nhiều bạn)*.

Việc tính toán trực tiếp $a_1, a_2$ cho phép ta dự đoán:
$$a_n = \frac{1}{2}\left(2 + (-1)^{n+1}\sqrt{3}\right) \quad \forall n \ge 0. \tag{*}$$
Bây giờ, ta sẽ chứng minh $(*)$ bằng phương pháp quy nạp theo $n \in \mathbb{N}$.

Từ giả thiết của bài toán, dễ thấy khẳng định $(*)$ đúng với $n = 0$.

Giả sử khẳng định $(*)$ đúng đến $n = k,\; k \in \mathbb{N}$, nghĩa là $a_k = \dfrac{1}{2}\left(2 + (-1)^{k+1}\sqrt{3}\right)$. Khi đó, từ công thức xác định dãy $\{a_n\}$ ta có:
$$\begin{aligned}
a_{k+1} &= \frac{1}{2}\left(2 + (-1)^{k+1}\sqrt{3}\right)\left[\left(2 + (-1)^{k+1}\sqrt{3}\right)^2 - 5\left(2 + (-1)^{k+1}\sqrt{3}\right) + 5\right]^2 \\
&= \frac{1}{2}\left(2 + (-1)^{k+1}\sqrt{3}\right)\left(2 - (-1)^{k+1}\sqrt{3}\right)^2 \\
&= \frac{1}{2}\left(2 + (-1)^{k+2}\sqrt{3}\right).
\end{aligned}$$
Kết quả vừa nhận được cho thấy, khẳng định $(*)$ cũng đúng với $n = k + 1$. Vậy, theo nguyên lí quy nạp, số hạng tổng quát $a_n$ được cho bởi công thức $(*)$.

**Nhận xét.**
1. Có rất nhiều bạn gửi lời giải cho bài toán. Chỉ có hai bạn cho lời giải sai (một bạn do tính toán nhầm lẫn, và bạn còn lại do không thuộc các công thức biến đổi lượng giác cơ bản!). Nhiều bạn trên khắp cả nước có lời giải tốt như Lê Hải Tần (Gia Lai), Võ Chí Hòa (Đắk Lắk), Nguyễn Ngọc Biên (TP Hồ Chí Minh), Phan Anh Huy (Đà Nẵng), Cao Thế Anh, Đoàn Xuân Vinh (Thừa Thiên – Huế), Trương Cao Dũng (Thanh Hóa), Đỗ Ngọc Đức, Nghiêm Thanh Tùng (Hà Nội), Nguyễn Sĩ Phong, Nguyễn Việt Anh B (ĐHQG Hà Nội)...
2. Từ bài đã ra, bạn *Lê Hải Tần* (Gia Lai) đã đề xuất **bài toán khái quát** sau:
   > Cho số thực không âm $a$ và cho dãy số $\{a_n\}$ được xác định như sau: $a_0 = a,\; a_{n+1} = a_n(4a_n^2 - 10a_n + 5)^2\;\forall n \in \mathbb{N}$. Hãy xác định số hạng tổng quát $a_n$.

   Chỉ bằng các kiến thức được đề cập tới trong SGK PTTH (không phân ban) hiện hành, bạn L.H. Tần đã giải đúng và khá ngắn gọn bài toán nói trên. Đáp số của bài toán đó:
   - Nếu $a = 0$ thì $a_n = 0\;\forall n \in \mathbb{N}$.
   - Nếu $0 < a < 2$ thì $a_n = 2\cos^2(5^n \varphi)\;\forall n \in \mathbb{N}$, với $\varphi \in \left(0, \dfrac{\pi}{2}\right)$ sao cho $\cos\varphi = \dfrac{\sqrt{a}}{\sqrt{2}}$.
   - Nếu $a \ge 2$ thì $a_n = 1 + \dfrac{1}{2}\left[(t_1^{5^n})^2 + (t_2^{5^n})^2\right]\;\forall n \in \mathbb{N}$, ở đây $t_1, t_2$ là hai nghiệm (thực) của phương trình (ẩn $t$): $t^2 - \sqrt{2a}\,t + 1 = 0$.

— *Nguyễn Khắc Minh*

---

## Bài T8/227

**Đề bài.** Tìm các số dương $a$ ($a > 2$) thỏa mãn:
$$\int_0^1 \frac{(1 - t^2)\,dt}{t^4 + at^2 + 1} = \frac{\pi}{8}. \tag{1}$$

**Lời giải** *(của đa số các bạn)*.

Đặt $\dfrac{\sqrt{a - 2}\,t}{1 + t^2} = x$ thì $dx = \dfrac{\sqrt{a - 2}\,(1 - t^2)}{(1 + t^2)^2}\,dt$.

Khi đó:
$$\begin{aligned}
\int \frac{(1 - t^2)\,dt}{t^4 + at^2 + 1} &= \frac{1}{\sqrt{a - 2}} \int \frac{\sqrt{a - 2}\,\dfrac{1 - t^2}{(1 + t^2)^2}\,dt}{1 + \dfrac{a - 2}{(1 + t^2)^2}\,t^2} \\
&= \frac{1}{\sqrt{a - 2}} \int \frac{dx}{1 + x^2} = \frac{1}{\sqrt{a - 2}}(\operatorname{arctg} x + C).
\end{aligned}$$
Suy ra:
$$\int_0^1 \frac{(1 - t^2)\,dt}{t^4 + at^2 + 1} = \left.\frac{1}{\sqrt{a - 2}}\operatorname{arctg}\frac{\sqrt{a - 2}\,t}{1 + t^2}\right|_0^1 = \frac{1}{\sqrt{a - 2}}\operatorname{arctg}\frac{\sqrt{a - 2}}{2}.$$
Do vậy:
$$(1) \iff \operatorname{arctg}\frac{\sqrt{a - 2}}{2} = \frac{\pi}{8}\sqrt{a - 2}. \tag{*}$$

Đặt $\dfrac{1}{2}\sqrt{a - 2} = x$ thì $x > 0$ và $(*) \iff \dfrac{\operatorname{arctg} x}{x} = \dfrac{\pi}{4}$.

Xét hàm $f(x) = \dfrac{\operatorname{arctg} x}{x}$ ($x > 0$). Ta có:
$$f'(x) = \frac{\dfrac{x}{1 + x^2} - \operatorname{arctg} x}{x^2} = \frac{g(x)}{x^2}, \quad \text{với } g(x) = \frac{x}{1 + x^2} - \operatorname{arctg} x.$$
Ta có:
$$g'(x) = \frac{(1 + x^2) - 2x^2}{(1 + x^2)^2} - \frac{1}{1 + x^2} = \frac{-2x^2}{(1 + x^2)^2} < 0, \quad \forall x > 0.$$
Vậy $g(x)$ nghịch biến và $g(x) < g(0) = 0$. Suy ra $f'(x) < 0$ và $f(x)$ nghịch biến trong $(0, +\infty)$. Mặt khác, $f(1) = \dfrac{\pi}{4}$ nên:
$$(*) \iff \frac{\sqrt{a - 2}}{2} = 1 \iff a = 6.$$

**Nhận xét.** Các bạn có lời giải tốt tiêu biểu: Cao Thế Anh, Đoàn Xuân Vinh (Quốc học Huế), Nguyễn Minh Tuấn, Trần Chí Hòa (Quảng Bình), Nguyễn Phước Hiệp, Phí Anh Hùng (Quảng Nam – Đà Nẵng), Võ Tất Thắng (Amsterdam Hà Nội), Hoàng Tiến Thắng (Minh Hải), Nguyễn Sĩ Huy (ĐHSP Hà Nội), Phan Anh Đức (Hải Hưng), Nguyễn Vũ Hưng (ĐHNN Hà Nội), Nguyễn Thanh (Nghệ An), Trần Nguyên Ngọc (ĐHKHTN Hà Nội). — *Nguyễn Văn Mậu*

---

## Bài T9/227

**Đề bài.** Cho tứ diện $OABC$ vuông ở $O$, có chiều cao $OH = h$ và độ dài các cạnh của tam diện vuông: $OA = a,\; OB = b,\; OC = c$. Chứng minh rằng:
$$a\operatorname{cotg} A + b\operatorname{cotg} B + c\operatorname{cotg} C \ge 3h$$
(trong đó $A, B$ và $C$ là các góc của tam giác $ABC$).

**Lời giải.** Đặt $BC = a',\; CA = b',\; AB = c'$, thế thì:
$$a'^2 = b^2 + c^2, \qquad b'^2 = c^2 + a^2, \qquad c'^2 = a^2 + b^2.$$
Ta có (định lí hàm số côsin):
$$\cos A = \frac{b'^2 + c'^2 - a'^2}{2b'c'} = \frac{a^2}{b'c'}.$$
Do đó:
$$\operatorname{cotg} A = \frac{\cos A}{\sin A} = \frac{a^2}{b'c'\sin A} = \frac{a^2}{2S} \implies a\operatorname{cotg} A = \frac{a^3}{2S}$$
(trong đó $S$ là diện tích tam giác $ABC$) và hai đẳng thức tương tự. Cuối cùng thu được:
$$a\operatorname{cotg} A + b\operatorname{cotg} B + c\operatorname{cotg} C = \frac{a^3 + b^3 + c^3}{2S}. \tag{1}$$
Mặt khác, nếu $V$ là thể tích của tứ diện vuông $OABC$ thì ta có hệ thức:
$$6V = abc = 2Sh. \tag{2}$$
Từ $(1)$ và $(2)$, ta được:
$$a\operatorname{cotg} A + b\operatorname{cotg} B + c\operatorname{cotg} C = \frac{a^3 + b^3 + c^3}{abc}\,h. \tag{3}$$
Lại có (bất đẳng thức Cô-si):
$$a^3 + b^3 + c^3 \ge 3abc. \tag{4}$$
Từ $(3)$ và $(4)$ ta được bất đẳng thức cần tìm. Dấu đẳng thức đạt được khi và chỉ khi $a = b = c$, tức là tứ diện vuông cân.

**Nhận xét.** Khá đông các bạn tham gia giải bài toán này và nói chung đều đưa ra lời giải như trên. Có một số bạn thiết lập trực tiếp các hệ thức $a^2\operatorname{tg} A = b^2\operatorname{tg} B = c^2\operatorname{tg} C (= 2S)$ (rút từ một bài toán trong Bộ đề thi TS môn Toán) rồi từ đó thu được hệ thức $(1)$ như cách giải đã nêu. — *Nguyễn Đăng Phát*

---

## Bài T10/227

**Đề bài.** Sử dụng véctơ, hãy chứng minh rằng đường tròn Ơ-le (đường tròn 9 điểm) của một tam giác thì tiếp xúc trong với đường tròn nội tiếp tam giác đó.

**Lời giải.** Gọi $H, O, I$ và $\omega$ lần lượt là trực tâm, tâm các đường tròn ngoại tiếp, nội tiếp và đường tròn Ơle của tam giác $ABC$; $a, b, c$ và $R, r$ là độ dài các cạnh và bán kính các đường tròn ngoại và nội tiếp tam giác đó (chú ý rằng $\omega$ là trung điểm của $OH$). Từ các hệ thức véctơ quen thuộc:
$$\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}, \qquad a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \overrightarrow{0},$$
ta được:
$$2p\overrightarrow{OI} = a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC}, \tag{1}$$
$$2p\overrightarrow{O\omega} = p\overrightarrow{OA} + p\overrightarrow{OB} + p\overrightarrow{OC}, \tag{2}$$
và do đó:
$$\overrightarrow{O\omega} - \overrightarrow{OI} = \overrightarrow{I\omega} = \frac{p - a}{2p}\overrightarrow{OA} + \frac{p - b}{2p}\overrightarrow{OB} + \frac{p - c}{2p}\overrightarrow{OC} \tag{3}$$
(trong đó $2p = a + b + c$).

Bình phương vô hướng hai vế của $(3)$, ta được:
$$\begin{aligned}
\omega I^2 = d^2 &= \frac{(p - a)^2 + (p - b)^2 + (p - c)^2}{4p^2}R^2 \\
&\quad + \frac{(p - b)(p - c)}{4p^2}(2R^2 - a^2) + \frac{(p - c)(p - a)}{4p^2}(2R^2 - b^2) \\
&\quad + \frac{(p - a)(p - b)}{4p^2}(2R^2 - c^2) \\
&= \frac{R^2}{4} - \frac{(p - b)(p - c)a^2 + (p - c)(p - a)b^2 + (p - a)(p - b)c^2}{4p^2}. \tag{4}
\end{aligned}$$
Sau khi biến đổi (chẳng hạn $4(p - b)(p - c) = (2p - 2b)(2p - 2c) = (c + a - b)(a + b - c)$), ta được:
$$\begin{aligned}
(p - b)(p - c)a^2 + (p - c)(p - a)b^2 + (p - a)(p - b)c^2 &= \frac{1}{4}\left[a^4 + b^4 + c^4 - 2(b^2c^2 + c^2a^2 + a^2b^2) + 4pabc\right] \\
&= \frac{1}{4}(4pabc - 16S^2) = pabc - 4p^2 r^2 \\
&= 4p^2 r(R - r). \tag{5}
\end{aligned}$$
Từ $(4)$ và $(5)$ ta thu được:
$$\omega I^2 = d^2 = \frac{R^2}{4} - Rr + r^2 = \left(\frac{R}{2} - r\right)^2.$$
Để ý rằng $R \ge 2r$, nên ta được:
$$d = \omega I = \frac{R}{2} - r, \tag{6}$$
hay là:
$$d = \omega I = \rho - r \tag{6'}$$
(trong đó $\rho = \dfrac{R}{2}$ là bán kính đường tròn Ơle).

Điều đó chứng tỏ rằng đường tròn Ơle $\left(\omega,\; \rho = \dfrac{R}{2}\right)$ tiếp xúc trong với đường tròn $(I, r)$ nội tiếp tam giác.

**Nhận xét.** Tất cả các bạn tham gia giải bài toán này đều cho lời giải đúng. Tuy nhiên, có một số bạn đã sử dụng những hệ thức không quen thuộc lắm, chẳng hạn $9IG^2 = p^2 - 16Rr + 5r^2$ (trong đó $G$ là trọng tâm tam giác). Hệ thức này đúng, nhưng cần phải chứng minh cẩn thận. — *Nguyễn Đăng Phát*

---

## Bài L1/227

**Đề bài.** Cho mạch điện mắc theo sơ đồ vẽ trên hình 1 với $u_{AB} = U\sqrt{2}\sin\omega t$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/figures/fig-03-l1-227-mach.svg' | relative_url }}" alt="Hình 1 Bài L1/227 — Sơ đồ mạch điện xoay chiều gồm R1, C, L, R2">
  <figcaption>Hình 1 — Sơ đồ mạch điện Bài L1/227</figcaption>
</figure>

1. Để cho hệ số công suất của toàn mạch bằng $1$ thì $R_1, R_2, L, C$ và $\omega$ phải thỏa mãn hệ thức như thế nào?
2. Cho $R_1 = 100\,\Omega,\; C = \dfrac{100}{\pi}\,\mu\text{F}$ và tần số $f = 50\,\text{Hz}$. Hãy tính các giá trị của $R_2$ và $L$ để hệ số công suất của toàn mạch bằng $1$ đồng thời hiệu điện thế $U_{AM}$ và $U_{MB}$ có cùng một giá trị hiệu dụng.

**Hướng dẫn giải.**

1) Dùng phương pháp giản đồ véctơ, xét đoạn mạch $AM$ và $MB$ ta có các giản đồ tương ứng sau đó ghép $2$ giản đồ đó, dùng véctơ $\vec{I}$ làm trục sao cho $\vec{U}_{AB} = \vec{U}_{AM} + \vec{U}_{MB}$ cùng phương với $\vec{I}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/231/figures/fig-04-l1-227-giando.svg' | relative_url }}" alt="Giản đồ véctơ cho đoạn mạch AM, MB và toàn mạch AB trong Bài L1/227">
  <figcaption>Giản đồ véctơ Bài L1/227</figcaption>
</figure>

Từ các giản đồ suy ra $I_1 = I\cos\alpha,\; I_2 = I\cos\beta$,
$$\operatorname{tg}\alpha = \frac{I_C}{I_1} = R_1\omega C, \qquad \operatorname{tg}\beta = \frac{I_L}{I_2} = \frac{R_2}{\omega L};$$
$$U_{AM} = R_1 I\cos\alpha, \qquad U_{MB} = R_2 I\cos\beta,$$
và ngoài ra $U_{MB}\sin\beta = U_{AM}\sin\alpha$.

Từ đó rút ra hệ thức:
$$\frac{R_1^2 C}{R_2^2 L} = \frac{1 + R_1^2\omega^2 C^2}{R_2^2 + \omega^2 L^2}. \tag{1}$$

2) Để $U_{AM} = U_{MB}$ phải có:
$$R_1\cos\alpha = R_2\cos\beta \tag{2}$$
với $\cos\alpha = \dfrac{1}{\sqrt{1 + R_1^2\omega^2 C^2}},\; \cos\beta = \dfrac{\omega L}{\sqrt{R_2^2 + \omega^2 L^2}}$.

Từ $(1)$ và $(2)$ suy ra $R_1 = R_2 = 100\,\Omega$; $\omega L = \dfrac{1}{\omega C}$, rút ra $L = \dfrac{1}{\pi}\,\text{H}$.

**Nhận xét.** Các em có lời giải tốt: Nguyễn Thanh Long (Quảng Bình), Vũ Duy Hải (Nam Hà), Hồ Cảnh Liêm (Quảng Trị), Phùng Duy Hưng, Tô Quang Chính (Thái Bình), Phan Thành Long (Hải Hưng), Trần Thanh Xuân (Vĩnh Phú), Nguyễn Thành Hưng (Quảng Ngãi). — *Mai Anh*

---

## Bài L2/227

**Đề bài.** Người phụ trách thang máy của một tòa nhà cao tầng là một người làm việc đúng giờ. Ông ta đã treo trên tường thang máy một đồng hồ quả lắc chạy đúng để biết khi nào hết giờ làm việc trong ngày. Hỏi ông ta có kết thúc công việc đúng giờ hay không? Cho biết thời gian chuyển động (theo đồng hồ đứng yên) với véctơ gia tốc hướng lên và hướng xuống là như nhau, môđun của các gia tốc cũng như nhau.

**Hướng dẫn giải.** Gọi $t$ là thời gian thang máy đi lên hoặc đi xuống, $T$ là chu kì dao động của đồng hồ đứng yên so với mặt đất, thì số dao động toàn phần của đồng hồ này trong $2t$ giây sẽ là:
$$N_1 = \frac{2t}{T} = \frac{2t}{2\pi\sqrt{\dfrac{l}{g}}} = \frac{t}{\pi}\sqrt{\frac{g}{l}}.$$
Gọi $T_1$ và $T_2$ là chu kì dao động của đồng hồ trong thang máy khi véctơ gia tốc $\vec{a}$ hướng lên và hướng xuống, ta có:
$$T_1 = 2\pi\sqrt{\frac{l}{g + a}}, \qquad T_2 = 2\pi\sqrt{\frac{l}{g - a}}$$
(tính theo đồng hồ đứng yên).

Số lần dao động tổng cộng khi thang máy đi lên và đi xuống là:
$$N_2 = \frac{t}{T_1} + \frac{t}{T_2} = \frac{t}{2\pi\sqrt{l}}(\sqrt{g + a} + \sqrt{g - a}).$$
Vì $\sqrt{g + a} + \sqrt{g - a} < 2\sqrt{g}$ nên $N_2 < N_1$.

Suy ra người ấy làm việc lâu hơn mức bình thường.

**Nhận xét.** Các em có lời giải đúng: Tô Quang Chính (Thái Bình), Nguyễn Thị Kim Oanh (Vĩnh Phú), Phạm Hồng Thái (Quảng Bình). — *MA*
