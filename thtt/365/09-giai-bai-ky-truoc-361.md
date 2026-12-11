---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 361)"
slug: "09-giai-bai-ky-truoc-361"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 365
month: "11"
year: 2007
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/365/09-giai-bai-ky-truoc-361/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/photos/banner-giaibai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/361
*Số $(\overline{9x})^8$, với $x \in \{0, 1, 2, \ldots, 9\}$, viết trong hệ thập phân có bao nhiêu chữ số?*

**Lời giải.** Ta có $(\overline{9x})^8 < 100^8 < 10^{16}$ với mọi $x \in \{0, 1, \ldots, 9\}$ (1). Mặt khác, ta chứng minh $90^8 > 10^{15}$, hay $9^8 > 10^7$ (2):

$$9^8 = 81^4 > 80^4 = 10^4 \cdot 8^4 = 10^4 \cdot (2^4)^3 = 10^4 \cdot 16^3 > 10^4 \cdot 10^3 = 10^7.$$

Từ (1) và (2) suy ra $10^{15} < (\overline{9x})^8 < 10^{16}$, nên $(\overline{9x})^8$ viết trong hệ thập phân có đúng $16$ chữ số. $\square$

*Nhận xét (Hoàng Trọng Hảo):* Nhiều bạn giải tốt (Nguyễn Hữu Dũng – Bắc Ninh, Nguyễn Xuân Trường – Nam Định, Phan Văn Tín & Hoàng Thị Ánh – Vĩnh Phúc, Trần Quang Minh – Bạc Liêu).

### Bài T2/361
*Gọi $H$ là giao điểm ba đường cao của tam giác nhọn $ABC$ và $M$ là trung điểm cạnh $BC$. Đường thẳng vuông góc với $MH$ ở $H$ cắt hai đường thẳng $AB$ và $AC$ tương ứng ở $P$ và $Q$. Chứng minh rằng $HP = HQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-t2-361.svg' | relative_url }}" alt="Hình vẽ Giải bài T2/361">
</figure>

**Lời giải.** Gọi $K$ là trực tâm $\triangle BPH$. Giả sử $BH \cap AC = B'$, $CH \cap AB = C'$, $BK \cap PQ = E$, $PK \cap BH = F$.
- Vì $BE \perp PQ$ nên $BE \parallel MH$, kết hợp $BM = CM$ suy ra $KH = CH$ (1).
- Vì $PF \perp BB'$ và $AC \perp BB'$ nên $PF \parallel AC$ (2).

Từ (1) và (2) suy ra $\triangle HKP = \triangle HCQ$ (g.c.g), do đó $HP = HQ$. $\square$

*Nhận xét (Nguyễn Minh Hà):* Các bạn có lời giải tốt: Phạm Hoàng Thiệu (Quảng Nam), Nguyễn Đức Anh (Hải Phòng), Nguyễn Hoàng Hào, Nguyễn Duy Anh, Nguyễn Thành Hưng (THCS Yên Lạc, Vĩnh Phúc).

### Bài T3/361
*Chứng minh rằng nếu $a, b, c, d$ là các số nguyên dương đôi một khác nhau sao cho biểu thức $T = \dfrac{a}{a+b} + \dfrac{b}{b+c} + \dfrac{c}{c+d} + \dfrac{d}{d+a}$ là một số nguyên thì tích $abcd$ là một số chính phương.*

**Lời giải.** Với các số dương $x, y, z$, ta có $\dfrac{x}{y+z} < \dfrac{x}{y}$, và nếu $x < y$ thì $\dfrac{x}{y} < \dfrac{x+z}{y+z}$. Áp dụng cho bốn phân số trong $T$:

$$\frac{a}{a+b+c+d} < \frac{a}{a+b} < \frac{a+c+d}{a+b+c+d},$$

và ba bất đẳng thức tương tự cho $b, c, d$. Cộng theo vế ta được $1 < T < 3$; vì $T \in \mathbb{Z}$ nên $T = 2$. Khi đó:

$$\left(\frac{a}{a+b} - 1\right) + \frac{b}{b+c} + \left(\frac{c}{c+d} - 1\right) + \frac{d}{d+a} = 0$$

$$\Leftrightarrow b\left(\frac{1}{b+c} - \frac{1}{a+b}\right) - d\left(\frac{1}{c+d} - \frac{1}{d+a}\right) = 0 \Leftrightarrow (a - c)\left(\frac{b}{(b+c)(a+b)} - \frac{d}{(d+a)(c+d)}\right) = 0.$$

Do $a \ne c$ nên $b(d+a)(c+d) = d(b+c)(a+b) \Leftrightarrow (b - d)(ac - bd) = 0$. Vì $b \ne d$ nên $ac = bd$, suy ra $abcd = (ac)^2$ là số chính phương. $\square$

*Nhận xét (Nguyễn Anh Dũng):* Các bạn giải tốt đến từ Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hà Nội, Hà Nam, Hà Tây, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Cần Thơ.

### Bài T4/361
*So sánh giá trị hai số $A = \displaystyle\min_{|y|\le 1}\max_{|x|\le 1}(x^2 + yx)$ và $B = \displaystyle\max_{|x|\le 1}\min_{|y|\le 1}(x^2 + yx)$.*

**Lời giải.**
- *Tính $A$:* Coi $x^2 + yx$ là hàm bậc hai theo $x \in [-1; 1]$, cực đại đạt tại đầu mút:

$$g(y) = \max_{|x|\le 1}(x^2 + yx) = \max\{1 - y, 1 + y\} = \begin{cases} 1 - y & (y \le 0) \\ 1 + y & (y \ge 0). \end{cases}$$

Suy ra $A = \displaystyle\min_{|y|\le 1} g(y) = g(0) = 1$.

- *Tính $B$:* Coi $x^2 + yx$ là hàm bậc nhất theo $y \in [-1; 1]$:

$$f(x) = \min_{|y|\le 1}(x^2 + yx) = \min\{x^2 + x, x^2 - x\} = \begin{cases} x^2 + x & (x \le 0) \\ x^2 - x & (x \ge 0). \end{cases}$$

Trên $[-1; 0]$ thì $x^2 + x \le 0$, trên $[0; 1]$ thì $x^2 - x \le 0$, do đó $B = \displaystyle\max_{|x|\le 1} f(x) = 0$.

Vậy $A > B$. $\square$ *(Phạm Thị Bạch Ngọc)*

### Bài T5/361
*Giải hệ phương trình:*

$$\begin{cases} \sqrt{x} + \sqrt{y} + \sqrt{z} - \dfrac{1}{\sqrt{x}} - \dfrac{1}{\sqrt{y}} - \dfrac{1}{\sqrt{z}} = \dfrac{8}{3} \\ x + y + z + \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{118}{9} \\ x\sqrt{x} + y\sqrt{y} + z\sqrt{z} - \dfrac{1}{x\sqrt{x}} - \dfrac{1}{y\sqrt{y}} - \dfrac{1}{z\sqrt{z}} = \dfrac{728}{27}. \end{cases}$$

**Lời giải.** Điều kiện $x, y, z > 0$. Đặt $a = \sqrt{x} - \dfrac{1}{\sqrt{x}}$, $b = \sqrt{y} - \dfrac{1}{\sqrt{y}}$, $c = \sqrt{z} - \dfrac{1}{\sqrt{z}}$. Ta có $x + \dfrac{1}{x} = a^2 + 2$, $x\sqrt{x} - \dfrac{1}{x\sqrt{x}} = a^3 + 3a$ (tương tự cho $y, z$). Hệ trở thành:

$$\begin{cases} a + b + c = \dfrac{8}{3} & (1) \\ a^2 + b^2 + c^2 = \dfrac{64}{9} & (2) \\ a^3 + b^3 + c^3 = \dfrac{512}{27} & (3) \end{cases}$$

Ta có $3(a+b)(b+c)(c+a) = (a+b+c)^3 - (a^3+b^3+c^3) = \left(\dfrac{8}{3}\right)^3 - \dfrac{512}{27} = 0$.
- Nếu $a + b = 0$ thì từ (1) có $c = \dfrac{8}{3}$, thay vào (2) được $a^2 + b^2 = 0 \Rightarrow a = b = 0$, suy ra $x = y = 1$ và $z = 9$.
- Tương tự với $b + c = 0$ được $(9; 1; 1)$, với $c + a = 0$ được $(1; 9; 1)$.

Vậy hệ có 3 nghiệm $(x; y; z) \in \{(1; 1; 9), (9; 1; 1), (1; 9; 1)\}$. $\square$ *(Trần Hữu Nam)*

### Bài T6/361
*Cho hình bình hành $ABCD$. Lấy điểm $M$ khác các đỉnh $A, B, C, D$ sao cho $\widehat{MDA} = \widehat{MBA}$ và hai điểm $B, D$ nằm trên hai nửa mặt phẳng bờ $AM$. Chứng minh rằng hai tam giác $MAB$ và $MCD$ có cùng trực tâm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-t6-361-h1.svg' | relative_url }}" alt="Hình 1 — Giải bài T6/361: Năm điểm A, M, H, D, E cùng thuộc đường tròn đường kính EH">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $H$ là trực tâm $\triangle MAB$, $MH \perp AB$ tại $K$. Dựng hình bình hành $ABME$ thì $DCME$ cũng là hình bình hành, suy ra $DE \parallel CM$, $MH \perp CD$ và $MH \perp EM$ (1).

Do $B, D$ khác phía bờ $AM$ nên $D, E$ cùng phía bờ $AM$. Lại có $\widehat{MEA} = \widehat{MBA} = \widehat{MDA}$, nên bốn điểm $A, M, D, E$ đồng viên (2).
- Nếu $H \ne A$: vì $HA \perp BM$ và $EA \parallel BM$ nên $\widehat{HAE} = 90^\circ$; lại có $\widehat{HME} = 90^\circ$ theo (1), nên $A, M, E, H$ cùng thuộc đường tròn đường kính $EH$. (Nếu $H \equiv A$ thì kết luận vẫn đúng.)

Kết hợp với (2) suy ra năm điểm $A, M, H, D, E$ cùng thuộc đường tròn đường kính $EH$, suy ra $DH \perp DE$, mà $DE \parallel CM$ nên $DH \perp CM$. Kết hợp $MH \perp CD$, ta được $H$ là trực tâm $\triangle MCD$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-t6-361-h2.svg' | relative_url }}" alt="Hình 2 — Phản ví dụ khi B và D cùng phía bờ AM">
  <figcaption>Hình 2 (Phản ví dụ khi bỏ điều kiện B, D khác phía bờ AM)</figcaption>
</figure>

*Nhận xét (Việt Hải):* Nếu không có điều kiện $B, D$ khác phía bờ $AM$ thì hai trực tâm $H_1, H_2$ có thể khác nhau (Hình 2); bạn Hồ Hữu Quân (9C, THCS Hồ Xuân Hương, Quỳnh Lưu, Nghệ An) đã phát hiện ra điểm tinh tế này.

### Bài T7/361
*Gọi $AD, BE, CF$ là các đường phân giác trong $\triangle ABC$ ($D \in BC, E \in CA, F \in AB$); $(O; R)$ là đường tròn ngoại tiếp $\triangle ABC$; $O_1, O_2, O_3$ là tâm ngoại tiếp các tam giác $ABD, BCE, ACF$. Chứng minh rằng $\dfrac{3}{2}R \le OO_1 + OO_2 + OO_3 < 2R$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-t7-361.svg' | relative_url }}" alt="Hình vẽ Giải bài T7/361">
</figure>

**Lời giải.** Đặt $BC = a, CA = b, AB = c$. Vì $OO_1$ là trung trực của $AB$ nên $\widehat{AOO_1} = \dfrac{1}{2}\widehat{AOB} = \widehat{ACB}$ và $\widehat{AO_1O} = 180^\circ - \widehat{ADB} = \widehat{ADC}$. Do đó $\triangle AOO_1 \sim \triangle ACD$ (g.g), suy ra:

$$OO_1 = \frac{R \cdot CD}{b}.$$

Vì $AD$ là phân giác góc $A$ nên $\dfrac{CD}{b} = \dfrac{a}{b + c}$, suy ra $OO_1 = \dfrac{aR}{b + c}$. Tương tự $OO_2 = \dfrac{bR}{c + a}$ và $OO_3 = \dfrac{cR}{a + b}$. Ta cần chứng minh:

$$\frac{3}{2} \le \frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} < 2.$$

- *Chiều phải:* Vì $a < b + c \Rightarrow a + b + c < 2(b + c) \Rightarrow \dfrac{a}{b+c} < \dfrac{2a}{a+b+c}$. Cộng ba bất đẳng thức tương tự được tổng $< 2$.
- *Chiều trái:* Theo bất đẳng thức Bunyakovsky: $2(a+b+c)\left(\dfrac{1}{a+b} + \dfrac{1}{b+c} + \dfrac{1}{c+a}\right) \ge 9$, trừ hai vế cho $3$ ta được tổng $\ge \dfrac{3}{2}$. $\square$ *(Nguyễn Xuân Bình)*

### Bài T8/361
*Cho $a, b, c > 0$ thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le 1$. Tìm giá trị nhỏ nhất của $P = [a + b] + [b + c] + [c + a]$.*

**Lời giải** *(theo Vũ Thanh Tú, 10A1, THPT Kẻ Sặt, Bình Giang, Hải Dương).* Theo bất đẳng thức AM–GM:

$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9 \Rightarrow a + b + c \ge 9.$$

Ta có $P + 3 = ([a+b]+1) + ([b+c]+1) + ([c+a]+1) > 2(a+b+c) \ge 18$, suy ra $P > 15$; vì $P \in \mathbb{Z}$ nên $P \ge 16$. Chọn $a = \dfrac{5}{2}, b = c = \dfrac{17}{5}$ có $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{84}{85} < 1$ và $P = 5 + 6 + 5 = 16$. Vậy $\min P = 16$. $\square$ *(Đặng Hùng Thắng)*

### Bài T9/361
*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x^3 - y) + 2y\big(3f^2(x) + y^2\big) = f(y + f(x))$ với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** Với mọi $x \in \mathbb{R}$:
- Chọn $y = x^3$: $f(0) + 2x^3(3f^2(x) + x^6) = f(x^3 + f(x))$ (1).
- Chọn $y = -f(x)$: $f(x^3 + f(x)) - 2f(x)(3f^2(x) + f^2(x)) = f(0)$ (2).

Cộng (1) và (2) thu được $2x^3(3f^2(x) + x^6) = 8f^3(x)$, hay:

$$0 = 4f^3(x) - x^3(3f^2(x) + x^6) = \big(f(x) - x^3\big)\left[\left(2f(x) + \frac{x^3}{4}\right)^2 + \frac{15}{16}x^6\right].$$

Nếu biểu thức trong ngoặc vuông bằng $0$ thì $x = 0, f(0) = 0$. Do đó mọi trường hợp đều cho $f(x) = x^3$ ($\forall x \in \mathbb{R}$). Thử lại thấy thỏa mãn. $\square$ *(Nguyễn Minh Đức)*

### Bài T10/361
*Chứng minh rằng với mọi tam giác $ABC$, ta đều có $-1 < 6\cos A + 3\cos B + 2\cos C < 7$.*

**Lời giải** *(theo Mạc Thế Trường, 10A1, THPT chuyên Vĩnh Phúc và nhiều bạn khác).*
- *Chiều trái:* Vì $\cos A + \cos B = 2\cos\dfrac{A+B}{2}\cos\dfrac{A-B}{2} \ge 0$, $\cos A + \cos C \ge 0$ và $\cos A > -1$ nên:

$$6\cos A + 3\cos B + 2\cos C = 3(\cos A + \cos B) + 2(\cos A + \cos C) + \cos A > -1.$$

- *Chiều phải:* Ta có:

$$6\cos A + 3\cos B + 2\cos C = 3(2\cos A + \cos B) + 2\cos C < \frac{1}{2}\big(9 + (2\cos A + \cos B)^2\big) - 2(\cos A\cos B - \sin A\sin B)$$

$$= \frac{1}{2}(9 + 4\cos^2 A + \cos^2 B + 4\sin A\sin B) \le \frac{1}{2}(9 + 4\cos^2 A + \cos^2 B + 4\sin^2 A + \sin^2 B) = 7.$$

Hơn nữa hai hằng số $-1$ và $7$ đều tối ưu (xét các tam giác suy biến $B = C \to 0$ và $A = B \to 0$). $\square$ *(Nguyễn Văn Mậu)*

### Bài T11/361
*Cho $\triangle ABC$ nội tiếp $(O; R)$. Gọi $E$ là trung điểm $AB$, $F \in AC$ sao cho $\dfrac{AF}{AC} = \dfrac{1}{3}$. Dựng hình bình hành $AEMF$. Chứng minh $MA + MB + MC \le \sqrt{11(R^2 - OM^2)}$. Với $(O; R)$ cố định, dựng $\triangle ABC$ để đẳng thức xảy ra.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-t11-361.svg' | relative_url }}" alt="Hình vẽ Giải bài T11/361">
</figure>

**Lời giải.** Ta có $\overrightarrow{AM} = \dfrac{1}{2}\overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{AC}$, suy ra $\dfrac{1}{6}\overrightarrow{MA} + \dfrac{1}{2}\overrightarrow{MB} + \dfrac{1}{3}\overrightarrow{MC} = \vec{0}$ (1).

Từ $R^2 = (\overrightarrow{OM} + \overrightarrow{MA})^2 = OM^2 + 2\overrightarrow{OM}\cdot\overrightarrow{MA} + MA^2$ và hai hệ thức tương tự cho $B, C$, nhân lần lượt với $\dfrac{1}{6}, \dfrac{1}{2}, \dfrac{1}{3}$ rồi cộng lại kết hợp (1) được:

$$R^2 - OM^2 = \frac{1}{6}MA^2 + \frac{1}{2}MB^2 + \frac{1}{3}MC^2.$$

Theo bất đẳng thức Bunyakovsky:

$$11(R^2 - OM^2) = (6 + 2 + 3)\left(\frac{1}{6}MA^2 + \frac{1}{2}MB^2 + \frac{1}{3}MC^2\right) \ge (MA + MB + MC)^2.$$

Đẳng thức xảy ra $\Leftrightarrow MA = 3MB = 2MC$ (5). Đặt $\overrightarrow{MB_1} = 3\overrightarrow{MB}$, $\overrightarrow{MC_1} = 2\overrightarrow{MC}$ thì $\triangle AB_1C_1$ đều có tâm $M$. Từ đó dựng được $\triangle ABC$ bằng cách dựng tam giác đều $A_1B_1C_1$ tâm $M_1$, lấy $B_2, C_2$ sao cho $\overrightarrow{M_1B_2} = \dfrac{1}{3}\overrightarrow{M_1B_1}$, $\overrightarrow{M_1C_2} = \dfrac{1}{2}\overrightarrow{M_1C_1}$, rồi vị tự và tịnh tiến đưa đường tròn ngoại tiếp $\triangle A_1B_2C_2$ về $(O; R)$. $\square$ *(Hồ Quang Vinh)*

### Bài T12/361
*Cho tứ diện $ABCD$ vuông tại $D$. Kí hiệu $x, y, z$ là số đo các góc nhị diện cạnh $BC, CA, AB$. Chứng minh $(2 + \tan^2 x)(2 + \tan^2 y)(2 + \tan^2 z) \ge 64$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-t12-361.svg' | relative_url }}" alt="Hình vẽ Giải bài T12/361 — Tứ diện vuông ABCD tại D">
</figure>

**Lời giải** *(theo Trịnh Quốc Đức – Thanh Hóa và Phạm Đức Mạnh – Quảng Ninh).* Dựng $DM \perp BC$ thì $AM \perp BC$, nên $x = \widehat{DMA}$ và $\tan x = \dfrac{DA}{DM}$. Đặt $DA = a, DB = b, DC = c$, ta có $\tan^2 x = \dfrac{a^2(b^2 + c^2)}{b^2 c^2}$. Áp dụng bất đẳng thức AM–GM hai lần:

$$2 + \tan^2 x = 2 + \frac{a^2(b^2 + c^2)}{b^2 c^2} \ge 2 + \frac{2a^2}{bc} \ge 4\sqrt{\frac{a^2}{bc}} = \frac{4a}{\sqrt{bc}}.$$

Tương tự $2 + \tan^2 y \ge \dfrac{4b}{\sqrt{ca}}$ và $2 + \tan^2 z \ge \dfrac{4c}{\sqrt{ab}}$. Nhân ba bất đẳng thức theo vế thu được tích $\ge 64$. Đẳng thức xảy ra $\Leftrightarrow a = b = c$ (tứ diện vuông cân tại $D$). $\square$ *(Nguyễn Đăng Phất)*

### Bài L1/361
*Trong mạch dao động $LC$, khi khóa $K$ ngắt, tụ $C_1$ tích điện $q_0$, tụ $C_2$ chưa tích điện. Bỏ qua điện trở thuần, hỏi sau khi đóng $K$ bao lâu thì điện tích trên $C_2$ đạt cực đại?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-l1-361-h1.svg' | relative_url }}" alt="Sơ đồ mạch LC với khóa K — Bài L1/361">
  <figcaption>Mạch dao động trước khi đóng khóa K</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-l1-361-h2.svg' | relative_url }}" alt="Sơ đồ mạch LC sau khi đóng khóa K — Bài L1/361">
  <figcaption>Mạch sau khi đóng khóa K</figcaption>
</figure>

**Lời giải.** Sau khi đóng $K$, gọi điện tích hai tụ là $q_1, q_2$ và dòng điện là $i = q_2'$. Theo định luật bảo toàn điện tích $q_1 + q_2 = q_0$ và định luật Ohm cho mạch kín:

$$-Li' = \frac{q_2}{C_2} - \frac{q_1}{C_1} \Rightarrow q_2'' + \frac{C_1 + C_2}{LC_1C_2}q_2 = \frac{q_0}{LC_1}.$$

Đặt $X = q_2 - \dfrac{q_0 C_2}{C_1 + C_2}$ và $\omega_0 = \sqrt{\dfrac{C_1 + C_2}{LC_1 C_2}}$ thì $X'' + \omega_0^2 X = 0$. Với điều kiện ban đầu $q_2(0) = 0, i(0) = 0$, ta giải được:

$$q_2(t) = \frac{q_0 C_2}{C_1 + C_2}(1 - \cos\omega_0 t).$$

Vậy $q_2$ đạt cực đại $q_{2\max} = \dfrac{2q_0 C_2}{C_1 + C_2}$ *(lưu ý bản in ghi $\dfrac{q_0 C_2}{C_1 + C_2}$)* lần đầu tại $t_1 = \dfrac{\pi}{\omega_0}$, và tổng quát tại $t_n = \dfrac{\pi}{\omega_0}(1 + 2n)$ ($n = 0, 1, 2, \ldots$). $\square$ *(Nguyễn Xuân Quang)*

### Bài L2/361
*Một quả cầu đồng chất bán kính $R$ thả vào chất lỏng, ở vị trí cân bằng tâm quả cầu cách mặt thoáng một đoạn $H$. Chứng tỏ quả cầu dao động điều hòa khi lệch khỏi vị trí cân bằng một đoạn nhỏ theo phương thẳng đứng và tìm chu kì dao động.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-l2-361-h1.svg' | relative_url }}" alt="Hình 1 — Tâm quả cầu nằm dưới mặt thoáng">
  <figcaption>Hình 1 (tâm O dưới mặt thoáng)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/figures/giai-l2-361-h2.svg' | relative_url }}" alt="Hình 2 — Tâm quả cầu nằm trên mặt thoáng">
  <figcaption>Hình 2 (tâm O trên mặt thoáng)</figcaption>
</figure>

**Lời giải.** Xét trường hợp tâm $O$ nằm dưới mặt thoáng ($L = R + H$ là chiều cao chỏm cầu ngập trong chất lỏng) và bỏ qua ma sát. Ở vị trí cân bằng:

$$mg - \frac{\pi\rho g L^2(3R - L)}{3} = 0 \Rightarrow m = \frac{\pi\rho L^2(3R - L)}{3}. \quad (1)$$

Khi quả cầu có li độ nhỏ $x$ ($|x| \ll L$), hợp lực tác dụng lên quả cầu là:

$$F = mg - \frac{\pi\rho g(L + x)^2(3R - L - x)}{3} = -\pi\rho g\left(L(2R - L)x + (R - L)x^2 - \frac{1}{3}x^3\right) \approx -\pi\rho g L(2R - L)x.$$

Thay (1) vào phương trình chuyển động $mx'' = F$ thu được:

$$x'' + \frac{3g(2R - L)}{L(3R - L)}x = 0.$$

Vậy quả cầu dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{3g(2R - L)}{L(3R - L)}}$ và chu kì $T = 2\pi\sqrt{\dfrac{L(3R - L)}{3g(2R - L)}}$. Trường hợp tâm $O$ nằm trên mặt thoáng ($L = R - H$) cho cùng công thức theo $L$. $\square$ *(Nguyễn Văn Thuận)*

---

**Sửa lại cho đúng (THTT số 364, tháng 10/2007):** Trang 1, cột phải, dòng 9 từ dưới lên xin đọc lại là:

$$B = 2 : \sqrt{\left(\frac{2}{b + 1}\right)^2} = b + 1 = \sqrt[4]{5} + 1.$$
