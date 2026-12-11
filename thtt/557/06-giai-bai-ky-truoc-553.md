---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/553 – T12/553, L1/553 – L2/553)"
slug: "06-giai-bai-ky-truoc-553"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 557
month: 11
year: 2023
magazine_pages: "22–30"
lang: vi
permalink: /thtt/557/06-giai-bai-ky-truoc-553/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/553.** *Cho $625$ số nguyên dương $1, 2, 3, \dots, 625$ ta chọn ra $312$ số sao cho không có hai số nào có tổng bằng $625$. Chứng minh trong $312$ số được chọn bao giờ cũng có ít nhất hai số chính phương.*

**Lời giải.** Ta thấy:
$$625 = 25^2 = 49 + 576 = 225 + 400$$
với $49 = 7^2$; $576 = 24^2$; $225 = 15^2$; $400 = 20^2$. Ta chia tập số gồm $624$ số nguyên $1; 2; 3; \dots; 624$ thành $312$ nhóm, mỗi nhóm gồm hai số nguyên dương sao cho tổng hai số đó bằng $625$, tức là mỗi nhóm có dạng $\{n; 625 - n\}$ với $1 \le n \le 312$. Nhóm thứ nhất là $\{1; 624\}$, nhóm thứ hai là $\{2; 623\}$, ..., nhóm thứ $49$ là $\{49; 576\}$, ..., nhóm thứ $225$ là $\{225; 400\}$, ..., nhóm thứ $312$ là $\{312; 313\}$. Giả sử đã chọn được $312$ số sao cho không có hai số nào có tổng bằng $625$ thì hai số bất kì được chọn không thể thuộc cùng một nhóm. Xảy ra hai trường hợp sau:

1) Trong $312$ số được chọn thì mỗi số thuộc một nhóm. Lúc đó số thuộc nhóm thứ $49$ và số thuộc nhóm thứ $225$ là hai số chính phương.

2) Trong $312$ số được chọn có số $625 = 25^2$, với $311$ số còn lại thì mỗi số thuộc một nhóm. Lúc đó một số $a$ hoặc thuộc nhóm thứ $49$, hoặc nhóm thứ $225$ nên là số chính phương; như thế trong $312$ số được chọn có hai số chính phương là $a$ và $625$.

Như vậy trong $312$ số được chọn bao giờ cũng có ít nhất hai số chính phương.

*Nhận xét (Nguyễn Việt Hải):* Một số bạn lập luận chưa đầy đủ hoặc xét thiếu trường hợp khi chọn $311$ số từ $312$ nhóm. Có 7 bạn ở Vĩnh Phúc, Hà Nội và Hà Tĩnh gửi lời giải đúng.

---

**Bài T2/553.** *Cho tam giác $ABC$ có $\widehat{BAC} = 15^\circ$, $\widehat{ABC} = 60^\circ$. Đặt $AB = a$. Tính $BC, CA$ theo $a$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/06-t2-553.svg' | relative_url }}" alt="Hình vẽ Bài T2/553">
</figure>

**Lời giải.** *(Của các bạn gửi bài).* Dựng tam giác đều $ABD$ (hình vẽ) và $CH$ vuông góc với $AD$. Ta có:
$$\widehat{DCH} = 30^\circ, \quad \widehat{HAC} = \widehat{HCA} = 45^\circ.$$

Đặt $CD = 2x$, trong nửa tam giác đều $CDH$ ta có: $HD = x$, $CH = \sqrt{3}x$.

Vì $AD = AH + HD = HC + HD$ nên ta có: $a = AD = x(1 + \sqrt{3})$.

Vậy $x = \dfrac{a}{1 + \sqrt{3}} = \dfrac{a(\sqrt{3} - 1)}{2}$. Trong tam giác vuông cân $AHC$ ta có $AC = \sqrt{2}CH$ cho nên:
$$AC = \sqrt{2} \cdot (\sqrt{3}x) = \frac{\sqrt{6}\,a(\sqrt{3} - 1)}{2} = \frac{a(\sqrt{18} - \sqrt{6})}{2}.$$

Ngoài ra, ta cũng có:
$$BC = BD - CD = a - 2x = a - a(\sqrt{3} - 1) = 2a - a\sqrt{3}.$$

*Nhận xét (Vũ Đình Hòa):* Có 7 bạn lớp 6 và lớp 7 đến từ TP. Hồ Chí Minh, Cần Thơ, Nghệ An, Quảng Ngãi và Gia Lai có lời giải tốt.

---

**Bài T3/553.** *Cho tập $A = \{1, 2, \dots, 2023\}$. Hỏi có thể chọn ra nhiều nhất bao nhiêu phần tử của $A$ sao cho trong những phần tử được chọn ra không tồn tại ba phần tử $a, b, c$ mà $a - b$ chia hết cho $c$?*

**Lời giải.** Tập hợp $B = \{1012, 1013, \dots, 2023\}$ không chứa ba phần tử $a, b, c$ nào mà $a - b$ chia hết cho $c$ vì với mọi bộ ba $a, b, c$ thì $0 < |a - b| \le 1011 < 1012 < c$. Chú ý là tập $B$ có $1012$ phần tử.

Ta chứng minh số phần tử nhiều nhất có thể chọn ra để thỏa mãn đề bài là $1012$, tức là trong $1013$ phần tử bất kỳ của $A$ luôn có ba phần tử $a, b, c$ thỏa mãn $a - b$ chia hết cho $c$.

**Cách 1.** Xét $1013$ phần tử bất kỳ của $A$ và gọi $c$ là phần tử nhỏ nhất trong $1013$ phần tử đó. Thế thì $c \le 1011$. Theo nguyên lý Dirichlet, trong $1012$ phần tử còn lại phải có hai phần tử $a, b$ có cùng số dư khi chia cho $c$, kéo theo $c \mid a - b$. Như vậy trong $1013$ phần tử bất kỳ của $A$ luôn có ba phần tử $a, b, c$ thỏa mãn $a - b$ chia hết cho $c$.

**Cách 2.** Xét tập $C = \{a_1, a_2, \dots, a_{1013}\}$ là một tập con $1013$ phần tử bất kỳ của $A$. Giả sử $a_1 < a_2 < \dots < a_{1013}$.

Khi đó, hai dãy $a_2 - a_1 < a_3 - a_1 < \dots < a_{1013} - a_1$ và $a_2 < a_3 < \dots < a_{1013}$ có $2024$ số hạng là các số nguyên dương không vượt quá $2023$ nên theo nguyên lý Dirichlet, tồn tại hai số hạng bằng nhau. Rõ ràng hai số hạng này phải thuộc hai dãy khác nhau, tức là tồn tại hai chỉ số $i > j > 1$ thỏa mãn $a_i - a_1 = a_j$, kéo theo $a_j \mid a_i - a_1$. Như vậy trong $1013$ phần tử bất kỳ của $A$ luôn có ba phần tử $a, b, c$ thỏa mãn $a - b$ chia hết cho $c$.

Vậy số phần tử nhiều nhất có thể chọn ra là $1012$.

*Nhận xét (Nguyễn Tiến Lâm):* Ý tưởng của bài toán là số lượng số chọn ra không thể lớn hơn giá trị của số nhỏ nhất. Nhiều bạn gửi bài nhưng chỉ có 1 bạn ở Hưng Yên có lời giải hoàn chỉnh.

---

**Bài T4/553.** *Cho tam giác $ABC$ ($BC > CA > AB$). Trên hai tia $BC$ và $CB$ lần lượt lấy hai điểm $D$ và $M$ sao cho $BD = CM = AB$. Trên hai tia $CA$ và $AC$ lần lượt lấy hai điểm $E$ và $N$ sao cho $CE = AN = BC$. Trên hai tia $AB$ và $BA$ lần lượt lấy hai điểm $F$ và $P$ sao cho $AF = BP = CA$. Chứng minh:*

*a) $S_{DEF} = S_{MNP}$;*

*b) $S_{DEF} > S_{ABC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/06-t4-553.svg' | relative_url }}" alt="Hình vẽ Bài T4/553">
</figure>

**Lời giải.** Từ giả thiết suy ra $BM = CD$, $CN = AE$, $AP = BF$. Do đó $S_{CEF} = S_{NAF} = S_{NBP}$.

a) Ta có: $S_{DEF} = S_{FCE} - S_{ECD} - S_{FCD}$.

Mặt khác:
$$\begin{aligned}
S_{ECD} + S_{FCD} &= S_{ADN} + S_{FBM} \\
&= S_{ACD} + S_{NCD} + S_{FBM} = S_{ABM} + S_{FBM} + S_{NBM} \\
&= S_{PBM} + S_{NBM}.
\end{aligned}$$

Do đó $S_{DEF} = S_{NBP} - S_{PBM} - S_{NBM} = S_{MNP}$.

b) Vì $S_{BNP} = S_{MNP} + S_{PBM} + S_{BMN} = S_{ABC} + S_{APN} + S_{BCN}$ nên BĐT cần chứng minh tương đương với
$$S_{APN} + S_{BCN} > S_{PBM} + S_{BMN} \Leftrightarrow S_{APN} + S_{MNC} > S_{PBM} \quad (1).$$

Chia cả hai vế của (2) *(tức (1))* cho $S_{ABC}$, ta được:
$$\frac{AP}{AB} \cdot \frac{AN}{AC} + \frac{NC}{AC} \cdot \frac{MC}{BC} > \frac{BP}{BA} \cdot \frac{BM}{BC} \quad (2).$$

Lại có: $AP = b - c$, $AN = a$, $NC = a - b$, $MC = c$, $BM = a - c$, $BP = b$.

Vậy (2) tương đương với
$$(b - c)a^2 + (a - b)c^2 > (a - c)b^2 \Leftrightarrow (b - c)(a - b)(a - c) > 0 \quad (\text{đúng do } a > b > c).$$

Như vậy, $S_{DEF} > S_{ABC}$.

*Nhận xét (Nguyễn Thanh Hồng):* Chỉ có 1 bạn ở Hà Tĩnh làm tốt bài toán trên.

---

**Bài T5/553.** *Giải phương trình:*
$$(4x^2 + x - 1)\sqrt{x^2 + x + 2} - (5x^2 + 3x + 4)\sqrt{x^2 - 1} = 0.$$

**Lời giải.** Vì $x^2 + x + 2 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{7}{4} > 0$ nên điều kiện để phương trình xác định là:
$$x^2 - 1 \ge 0 \Leftrightarrow \left[\begin{array}{l} x \le -1 \\ x \ge 1. \end{array}\right.$$

Đặt $a = \sqrt{x^2 + x + 2} > 0$; $b = \sqrt{x^2 - 1} \ge 0$. Ta có:
$$4x^2 + x - 1 = x^2 + x + 2 + 3(x^2 - 1) = a^2 + 3b^2;$$
$$5x^2 + 3x + 4 = 3(x^2 + x + 2) + 2(x^2 - 1) = 3a^2 + 2b^2.$$

Phương trình trở thành:
$$(a^2 + 3b^2)a - (3a^2 + 2b^2)b = 0 \Leftrightarrow a^3 - 3a^2b + 3ab^2 - b^3 = b^3 \Leftrightarrow (a - b)^3 = b^3 \Leftrightarrow a = 2b.$$

Ta được: $\sqrt{x^2 + x + 2} = 2\sqrt{x^2 - 1} \Leftrightarrow x^2 + x + 2 = 4(x^2 - 1)$
$$\Leftrightarrow 3x^2 - x - 6 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{1 - \sqrt{73}}{6} \\ x = \dfrac{1 + \sqrt{73}}{6} \end{array}\right. \quad (\text{thỏa mãn điều kiện}).$$

Vậy phương trình có tập hợp nghiệm là $S = \left\{\dfrac{1 - \sqrt{73}}{6}; \dfrac{1 + \sqrt{73}}{6}\right\}$.

*Nhận xét (Nguyễn Anh Dũng):* Điều then chốt là đưa phương trình về $\sqrt{x^2 + x + 2} = 2\sqrt{x^2 - 1}$. Có 14 bạn ở Nghệ An, Hà Tĩnh, TP. Hồ Chí Minh, Cần Thơ, Hà Nội và Quảng Trị giải tốt.

---

**Bài T6/553.** *Cho $a, b, c$ là ba số thực dương. Chứng minh rằng:*
$$\frac{a^5}{b^2\sqrt{(a^2 + 3ab + b^2)^3}} + \frac{b^5}{c^2\sqrt{(b^2 + 3bc + c^2)^3}} + \frac{c^5}{a^2\sqrt{(c^2 + 3ca + a^2)^3}} \ge \frac{3}{5\sqrt{5}} \quad (1).$$

**Lời giải.** *(Của bạn Tiết Trọng Khiêm).* Vì $5(a + b)^2 - 4(a^2 + 3ab + b^2) = (a - b)^2 \ge 0$ nên $5(a + b)^2 \ge 4(a^2 + 3ab + b^2)$. Suy ra:
$$\frac{a^5}{b^2\sqrt{(a^2 + 3ab + b^2)^3}} \ge \frac{a^5}{b^2\sqrt{\left(\dfrac{5(a + b)^2}{4}\right)^3}} = \frac{8a^5}{5\sqrt{5}b^2(a + b)^3} = \frac{8a^5}{5\sqrt{5}b^5\left(\dfrac{a + b}{b}\right)^3} = \frac{8\left(\dfrac{a}{b}\right)^5}{5\sqrt{5}\left(\dfrac{a}{b} + 1\right)^3} = \frac{8x^5}{5\sqrt{5}(x + 1)^3}$$
với $x = \dfrac{a}{b}$. Tương tự, với $y = \dfrac{b}{c}$ và $z = \dfrac{c}{a}$ ta có:
$$\frac{b^5}{c^2\sqrt{(b^2 + 3bc + c^2)^3}} \ge \frac{8y^5}{5\sqrt{5}(y + 1)^3}; \qquad \frac{c^5}{a^2\sqrt{(c^2 + 3ca + a^2)^3}} \ge \frac{8z^5}{5\sqrt{5}(z + 1)^3}.$$

Vậy để chứng minh (1) ta chỉ cần chứng minh
$$\frac{x^5}{(x + 1)^3} + \frac{y^5}{(y + 1)^3} + \frac{z^5}{(z + 1)^3} \ge \frac{3}{8} \quad (2).$$

Áp dụng bất đẳng thức Cauchy cho $5$ số ta được:
$$\frac{x^5}{(x + 1)^3} + \frac{x + 1}{16} + \frac{x + 1}{16} + \frac{x + 1}{16} + \frac{1}{8} \ge 5\sqrt[5]{\frac{x^5}{(x + 1)^3} \cdot \frac{x + 1}{16} \cdot \frac{x + 1}{16} \cdot \frac{x + 1}{16} \cdot \frac{1}{8}} = \frac{5x}{8}$$
$$\Rightarrow \frac{x^5}{(x + 1)^3} \ge \frac{7x}{16} - \frac{5}{16}.$$

Tương tự: $\dfrac{y^5}{(y + 1)^3} \ge \dfrac{7y}{16} - \dfrac{5}{16}$ và $\dfrac{z^5}{(z + 1)^3} \ge \dfrac{7z}{16} - \dfrac{5}{16}$.

Do $xyz = \dfrac{a}{b}\cdot\dfrac{b}{c}\cdot\dfrac{c}{a} = 1$ nên tiếp tục áp dụng bất đẳng thức Cauchy cho ba số dương, ta được:
$$\frac{x^5}{(x + 1)^3} + \frac{y^5}{(y + 1)^3} + \frac{z^5}{(z + 1)^3} \ge \frac{7}{16}(x + y + z) - \frac{15}{16} \ge \frac{7}{16}\cdot 3\sqrt[3]{xyz} - \frac{15}{16} = \frac{21}{16} - \frac{15}{16} = \frac{3}{8}.$$

Vậy (2), do đó (1) được chứng minh. Dấu bằng xảy ra khi và chỉ khi $\dfrac{x^5}{(x + 1)^3} = \dfrac{x + 1}{16} = \dfrac{1}{8}$ và $x = y = z = 1$ hay $a = b = c$.

*Nhận xét (Tạ Duy Phượng):* Tất cả các bạn gửi bài đều giải đúng, gồm 19 bạn đến từ Bạc Liêu, Bình Định, Gia Lai, Hà Nội, Hà Tĩnh, Nghệ An, Phú Yên, Quảng Bình, Quảng Trị, Sóc Trăng, TP. Hồ Chí Minh và Vĩnh Long.

---

**Bài T7/553.** *Cho $x$ là số nguyên lớn hơn $1$ và $a, b \in \mathbb{N}^*$. Chứng minh hệ phương trình*
$$\begin{cases} x + 1 = 5^a \\ 1 + x^2 + x^4 + \dots + x^{2m - 2} = 5^b \end{cases}$$
*vô nghiệm với $\forall m \in \mathbb{N}^*$.*

**Lời giải.**

- Với $m = 1$, khi đó phương trình thứ hai của hệ trở thành $1 = 5^b \Leftrightarrow b = 0$, trái với giả thiết là $b \in \mathbb{N}^*$.
- Với $m \ge 2$. Giả sử tồn tại số nguyên $x_0$ ($x_0 > 1$) là nghiệm của hệ phương trình đã cho, ta có:
$$\begin{cases} x_0 + 1 = 5^a & (1) \\ 1 + x_0^2 + x_0^4 + \dots + x_0^{2m - 2} = 5^b & (2). \end{cases}$$

Do $a \in \mathbb{N}^*$ nên từ (1) suy ra: $x_0 + 1 \vdots 5 \Rightarrow x_0 \equiv -1 \pmod{5} \Rightarrow x_0^2 \equiv 1 \pmod{5} \quad (3)$.

- Với $m = 2$, thay vào (2) ta có $1 + x_0^2 = 5^b$, suy ra $x_0^2 \equiv -1 \pmod{5}$, điều này mâu thuẫn với (3).
- Với $m > 2$, biến đổi (2) thành $(1 + x_0^2)(1 + x_0^4 + \dots + x_0^{2m - 4}) = 5^b$ *(lưu ý: tách nhân tử $1 + x_0^2$ khi $m$ chẵn; khi $m$ lẻ ta dùng đồng dư trực tiếp từ (3): $1 + x_0^2 + \dots + x_0^{2m-2} \equiv m \pmod{5}$, và bản in tiếp tục trường hợp $1 + x_0^2 = 5^k$ cho $m$ chẵn)*. Do $x_0 > 1$ nên $1 + x_0^2 = 5^k$ ($k \in \mathbb{N}^*, k < b$). Do đó $1 + x_0^2 \vdots 5$ suy ra $x_0^2 \equiv -1 \pmod{5}$, điều này lại mâu thuẫn với (3).

Vậy với mọi $m \in \mathbb{N}^*$, hệ phương trình đã cho luôn vô nghiệm.

*Nhận xét (Phạm Thị Bạch Ngọc):* Các bạn tham gia đều dùng tính chất chia hết để chỉ ra hệ vô nghiệm; tuyên dương 4 bạn ở Gia Lai, Sóc Trăng và Quảng Bình.

---

**Bài T8/553.** *Cho tam giác $ABC$ có độ dài các cạnh $BC, CA, AB$ lần lượt là $a, b, c$. Gọi $l_a, l_b, l_c$ lần lượt là độ dài các đường phân giác trong kẻ từ các đỉnh $A, B, C$ của tam giác. Chứng minh rằng:*
$$\frac{a^2}{l_b l_c} + \frac{b^2}{l_c l_a} + \frac{c^2}{l_a l_b} \ge 4.$$

**Lời giải.** Gọi $p$ là nửa chu vi của tam giác $ABC$. Sử dụng công thức đường phân giác trong, định lí hàm số côsin cho tam giác $ABC$ và bất đẳng thức Cauchy ta có:
$$l_a = \frac{2bc\cos\dfrac{A}{2}}{b + c} = \frac{2bc\cdot\sqrt{\dfrac{1 + \cos A}{2}}}{b + c} = \frac{bc\sqrt{2}\cdot\sqrt{1 + \dfrac{b^2 + c^2 - a^2}{2bc}}}{b + c} = \frac{\sqrt{bc}\cdot\sqrt{(b + c)^2 - a^2}}{b + c} = \frac{2\sqrt{bc}}{b + c}\cdot\sqrt{p(p - a)} \le \sqrt{p(p - a)}.$$

Tương tự có: $l_b \le \sqrt{p(p - b)}$; $l_c \le \sqrt{p(p - c)}$.

Do đó:
$$l_a^2 + l_b^2 + l_c^2 \le p(p - a) + p(p - b) + p(p - c) = p^2 \Rightarrow p^2 \ge l_a^2 + l_b^2 + l_c^2 \ge l_a l_b + l_b l_c + l_c l_a.$$

Từ đó, áp dụng bất đẳng thức Schwarz ta thấy:
$$\frac{a^2}{l_b l_c} + \frac{b^2}{l_c l_a} + \frac{c^2}{l_a l_b} \ge \frac{(a + b + c)^2}{l_b l_c + l_c l_a + l_a l_b} \ge \frac{(a + b + c)^2}{p^2} = 4.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.

*Nhận xét (Hồ Quang Vinh):* Mấu chốt của lời giải là đánh giá $l_a \le \sqrt{p(p - a)}$ và $p^2 \ge l_a l_b + l_b l_c + l_c l_a$. Tất cả các bài gửi về đều đúng, tiêu biểu có 12 bạn từ Hà Nội, Nghệ An, Hà Tĩnh, Quảng Bình, Phú Yên, Gia Lai, Bình Định và Vĩnh Long.

---

**Bài T9/553.** *Tìm số dương $k$ lớn nhất sao cho*
$$a^2 + b^2 + c^2 + k(a + b + c) \ge 3 + k(ab + bc + ca)$$
*với mọi số dương $a, b, c$ thỏa mãn $abc = 1$.*

**Lời giải.** Trước tiên ta cần chứng minh bổ đề sau:

**Bổ đề:** Với mọi $a, b, c$ dương ta luôn có:
$$a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ca) \quad (1).$$
Đẳng thức xảy ra khi $a = b = c = 1$.

*Chứng minh.* Theo nguyên lý Dirichlet thì trong ba số $a, b, c$ luôn tồn tại hai số cùng lớn hơn hoặc bằng $1$, hoặc hai số cùng bé hơn hoặc bằng $1$. Không mất tính tổng quát, ta giả sử $b \ge 1, c \ge 1$ (hoặc $b \le 1, c \le 1$). Khi đó ta có:
$$\begin{aligned}
a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ca)
&\Leftrightarrow (a - 1)^2 + (b - c)^2 + 2abc + 2a - 2ab - 2ac \ge 0 \\
&\Leftrightarrow (a - 1)^2 + (b - c)^2 + 2a(bc + 1 - b - c) \ge 0 \\
&\Leftrightarrow (a - 1)^2 + (b - c)^2 + 2a(1 - b)(1 - c) \ge 0
\end{aligned}$$
đúng do $b \ge 1, c \ge 1$ (hoặc $b \le 1, c \le 1$). Đẳng thức xảy ra khi $a = b = c = 1$. Bổ đề (1) được chứng minh.

Quay lại bài toán, ta có:
$$a^2 + b^2 + c^2 + k(a + b + c) \ge 3 + k(ab + bc + ca) \quad (1).$$

Trong (1), thay $a = b = x, c = \dfrac{1}{x^2}$ ($x > 0$) ta được:
$$2x^2 + \frac{1}{x^4} + k\left(2x + \frac{1}{x^2}\right) \ge 3 + k\left(x^2 + \frac{2}{x}\right) \Leftrightarrow 2 + \frac{1}{x^6} + k\left(\frac{2}{x} + \frac{1}{x^4}\right) \ge \frac{3}{x^2} + k\left(1 + \frac{2}{x^3}\right).$$

Cho $x \to +\infty$ ta thu được $2 \ge k$.

Ta sẽ chứng minh $k = 2$ là số dương lớn nhất cần tìm, tức là cần chỉ ra:
$$a^2 + b^2 + c^2 + 2(a + b + c) \ge 3 + 2(ab + bc + ca) \quad (2).$$

Ta có:
$$a^2 + b^2 + c^2 + 2(a + b + c) \ge a^2 + b^2 + c^2 + 2 \cdot 3\sqrt[3]{abc} = a^2 + b^2 + c^2 + 6 = a^2 + b^2 + c^2 + 2abc + 1 + 3 \ge 2(ab + bc + ca) + 3$$
(theo bổ đề 1). Vậy $k = 2$ là số dương lớn nhất cần tìm.

*Nhận xét (Trần Hữu Nam):* 1) Việc sử dụng giới hạn để đánh giá $k \le 2$ là mấu chốt của bài toán. 2) Không dùng bổ đề 1, giả sử $a \ge b \ge c$ (nên $a \ge 1 \ge c$), ta viết trực tiếp $(2) \Leftrightarrow (a + c - b - 1)^2 + 4(a - 1)(1 - c) \ge 0$ (luôn đúng). Có 19 bạn ở 12 tỉnh thành gửi lời giải đúng.

---

**Bài T10/553.** *Chứng minh rằng $2^{2n} \mid \varphi(2^{2^{n-1}} + 1), \forall n \in \mathbb{N}^*, n \ge 4$, trong đó $\varphi(m)$ là số các số nguyên dương không vượt quá $m$ và nguyên tố cùng nhau với $m$, $m \in \mathbb{N}^*$.*

**Lời giải.** *(Dựa theo lời giải của bạn Đoàn Ngọc Duy, 12T, THPT chuyên Võ Nguyên Giáp, Quảng Bình).*

**Bổ đề.** Với $p$ là ước nguyên tố của $2^{2^k} + 1$ thì $p \equiv 1 \pmod{2^{k + 1}}$.

*Chứng minh.* Ta có: $p \mid 2^{2^k} + 1 \Rightarrow 2^{2^k} \equiv -1 \pmod{p} \Rightarrow 2^{2^{k + 1}} \equiv 1 \pmod{p}$.

Giả sử $a = \operatorname{ord}_p(2)$. Khi đó: $a \mid 2^{k + 1} \Rightarrow a = 2^h \mid 2^{k + 1} \Rightarrow h \le k + 1$.

Nếu $h < k + 1 \Rightarrow a = 2^h \mid 2^k \Rightarrow 2^{2^k} \equiv 1 \pmod{p}$. Mặt khác $2^{2^k} \equiv -1 \pmod{p}$ nên $1 \equiv -1 \pmod{p}$. Do đó $p \mid 2$, điều này vô lý (vì $2^{2^k} + 1$ là số lẻ nên $p$ là số lẻ). Vậy $h = k + 1$, tức là $a = 2^{k + 1}$. Theo định lý Fermat $2^{p - 1} \equiv 1 \pmod{p}$. Vậy $a \mid p - 1$ hay $p \equiv 1 \pmod{2^{k + 1}}$.

Trở lại bài toán: Theo bổ đề nếu $p$ là ước nguyên tố của $2^{2^{n - 1}} + 1$ thì $p \equiv 1 \pmod{2^n} \quad (1)$. Đặt $m = 2^{2^{n - 1}} + 1$.

- Nếu $m$ có ít nhất hai ước nguyên tố phân biệt $p$ và $q$ thì $\varphi(p)\varphi(q) \mid \varphi(m) \Leftrightarrow (p - 1)(q - 1) \mid \varphi(m)$. Theo (1), $p - 1$ và $q - 1$ chia hết cho $2^n$ nên $(p - 1)(q - 1)$ chia hết cho $2^n \cdot 2^n = 2^{2n}$. Do đó $2^{2n} \mid (p - 1)(q - 1) \mid \varphi(m)$.
- Nếu $m$ chỉ có duy nhất một ước nguyên tố $p$ thì $m = p^r$. Ta có:
$$p - 1 \mid m - 1 = 2^{2^{n - 1}} \Rightarrow p - 1 = 2^u \Rightarrow p = 2^u + 1.$$
Đặt $u = 2^v t$, $t$ lẻ. Khi đó $p = 2^u + 1 = 2^{2^v t} + 1$ chia hết cho $2^{2^v} + 1$ (do $t$ lẻ). Vì $p$ là số nguyên tố nên $p = 2^{2^v} + 1$.

Dễ thấy với mỗi số nguyên dương $a$ và $k$ ta có $a^{2^k} - 1 = (a - 1)(a + 1)(a^2 + 1)\dots(a^{2^{k - 1}} + 1)$. Suy ra $a^{2^h} + 1 \mid a^{2^k} - 1$ với mỗi $h \le k - 1$.

Nói riêng nếu $v \le n - 2$ thì $p = 2^{2^v} + 1 \mid 2^{2^{n - 1}} - 1 = m - 2$, suy ra $p \mid 2$. Điều này mâu thuẫn.

Vậy $v = n - 1$, tức là $p = 2^{2^{n - 1}} + 1 = m$.

Vậy $\varphi(m) = \varphi(p) = p - 1 = 2^{2^{n - 1}}$ chia hết cho $2^{2n}$ do $2^{n - 1} \ge 2n$ với mọi $n \ge 4$.

*Nhận xét (Đặng Hùng Thắng):* Có ít bạn tham gia giải bài này; ngoài bạn Duy còn có 2 bạn ở Vĩnh Long và Quảng Bình có lời giải tốt.

---

**Bài T11/553.** *Tìm hàm $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn*
$$xf(f(x + y)) = xf(y) + \frac{1}{f(x)}, \quad \forall x, y \in \mathbb{R}^+ \quad (1).$$

**Lời giải.** *(Dựa theo ý tưởng của đa số các bạn).* Giả sử tồn tại hàm $f : \mathbb{R}^+ \to \mathbb{R}^+$ thỏa mãn điều kiện (1). Thay $x$ bởi $y$ và ngược lại, ta thu được:
$$yf(f(x + y)) = yf(x) + \frac{1}{f(y)}, \quad \forall x, y \in \mathbb{R}^+ \quad (2).$$

Từ (1) và (2) suy ra:
$$f(x) - \frac{1}{xf(x)} = f(y) - \frac{1}{yf(y)}, \quad \forall x, y \in \mathbb{R}^+ \quad (3)$$
hay $f(x) - \dfrac{1}{xf(x)} = a, \forall x \in \mathbb{R}^+$ với $a$ là hằng số thực, hay $f^2(x) - af(x) - \dfrac{1}{x} = 0, \forall x \in \mathbb{R}^+$
$$\Leftrightarrow f(x) = \frac{1}{2}\left(a + \sqrt{a^2 + \frac{4}{x}}\right), \quad \forall x \in \mathbb{R}^+ \quad (4).$$

Thử lại, thay (4) vào (1) ta được:
$$\frac{a + \sqrt{a^2 + \dfrac{8}{a + \sqrt{a^2 + \dfrac{4}{x + y}}}}}{2} = \frac{a + \sqrt{a^2 + \dfrac{4}{y}}}{2} + \frac{2}{x\left(a + \sqrt{a^2 + \dfrac{4}{x}}\right)} \quad (5).$$

- Nếu $a > 0$, từ (5) cho $x, y \to +\infty$ ta có:
$$\frac{a + \sqrt{a^2 + \dfrac{4}{a}}}{2} = a \Rightarrow \sqrt{a^2 + \frac{4}{a}} = a \Rightarrow \frac{4}{a} = 0, \text{ vô lý.}$$
- Nếu $a \le 0$, trong (5) cho $x = 1$ và $y \to +\infty$ ta có:
$$\lim_{y \to +\infty} \text{VT}(5) = +\infty; \qquad \lim_{y \to +\infty} \text{VP}(5) = \frac{2}{a + \sqrt{a^2 + 4}}, \text{ vô lý.}$$

*Kết luận:* Không tồn tại $f(x)$.

*Nhận xét (Nguyễn Văn Mậu):* Có 5 bạn đến từ Bình Định, Vĩnh Long và Quảng Bình có lời giải đúng.

---

**Bài T12/553.** *Cho tam giác $ABC$, $O, H$ theo thứ tự là tâm đường tròn ngoại tiếp và trực tâm của tam giác. $A_0, B_0, C_0$ theo thứ tự là giao điểm của $AH, BH, CH$ và $BC, CA, AB$. $A_1$ là giao điểm của đường thẳng qua $B$ song song với $A_0B_0$ và đường thẳng qua $C$ song song với $A_0C_0$. $A_2$ là trung điểm của $AA_1$. Các điểm $B_2, C_2$ được xác định tương tự. Chứng minh tâm đường tròn ngoại tiếp tam giác $A_2B_2C_2$ thuộc $OH$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/06-t12-553.svg' | relative_url }}" alt="Hình vẽ Bài T12/553">
</figure>

**Lời giải.** Gọi $N, K$ theo thứ tự là tâm đường tròn Euler của tam giác $ABC$, tâm đường tròn ngoại tiếp của tam giác $A_2B_2C_2$.

Vì $BC_1 \parallel B_0C_0 \parallel CB_1$ và $B_2, C_2$ theo thứ tự là trung điểm của $BB_1, CC_1$ nên $B_2C_2 \parallel B_0C_0$.

Tương tự $C_2A_2 \parallel C_0A_0$; $A_2B_2 \parallel A_0B_0$.

Vậy các tam giác $A_2B_2C_2$ và $A_0B_0C_0$ có các cạnh tương ứng song song. Do đó $A_0A_2, B_0B_2, C_0C_2$ đồng quy tại một điểm, kí hiệu là $S \quad (1)$.

Từ đó, chú ý rằng $N, K$ theo thứ tự là tâm đường tròn ngoại tiếp các tam giác $A_0B_0C_0$ và $A_2B_2C_2$, suy ra $S, N, K$ thẳng hàng $(2)$.

Dễ thấy các bộ bốn điểm $(A, B, A_0, B_0)$ và $(A, C, A_0, C_0)$ cùng thuộc một đường tròn. Kết hợp với $BA_1 \parallel B_0A_0$; $CA_1 \parallel C_0A_0$, suy ra:
$$(BC, BA_1) \equiv (BA_0, B_0A_0) \equiv (BA, B_0A) \equiv (C_0A, CA) \equiv (C_0A_0, CA_0) \equiv (CA_1, CB) \equiv -(CB, CA_1) \pmod{\pi}.$$

Do đó tam giác $A_1BC$ cân tại $A_1$.

Từ đó, chú ý rằng tam giác $OBC$ cân tại $O$, suy ra $A_1O \perp BC$. Kết hợp với $AH \perp BC$, suy ra $A_1O \parallel AH$. Từ đó, chú ý rằng $A_2, N$ theo thứ tự là trung điểm của $AA_1, HO$, suy ra $A_2N \parallel AH \equiv A_0H$. Tương tự $B_2N \parallel B_0H$. Vậy các tam giác $NA_2B_2$ và $HA_0B_0$ có các cạnh tương ứng song song. Do đó $NH, A_0A_2, B_0B_2$ đồng quy $(3)$.

Từ (1) và (3) suy ra $H, N, S$ thẳng hàng $(4)$.

Từ (2) và (4) suy ra $H, N, K$ thẳng hàng. Kết hợp với $N$ là trung điểm của $OH$, suy ra $K$ thuộc $OH$ (đpcm).

*Nhận xét (Nguyễn Minh Hà):* Có 8 bạn ở Quảng Bình, Thừa Thiên Huế, Đà Nẵng, Phú Yên và Vĩnh Long tham gia giải bài. Một vài bạn coi $H$ là tâm đường tròn nội tiếp $\triangle A_0B_0C_0$ là chưa chính xác (chỉ đúng khi $\triangle ABC$ nhọn).

---

**Bài L1/553.** *Trên mặt thoáng của chất lỏng, tại hai điểm $A$ và $B$ cách nhau $20\text{ cm}$, người ta bố trí hai nguồn đồng bộ có tần số $20\text{ Hz}$. Tốc độ truyền sóng trên mặt thoáng chất lỏng $v = 50\text{ cm/s}$. Hình vuông $ABCD$ nằm trên mặt thoáng chất lỏng. $I$ là trung điểm của đoạn $CD$, $M$ là điểm nằm trên $CD$ gần $I$ nhất dao động với biên độ cực đại. Tính khoảng cách từ $M$ đến $I$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/figures/06-l1-553.svg' | relative_url }}" alt="Hình vẽ Bài L1/553">
</figure>

**Lời giải.** Ta xác định được $\lambda = \dfrac{v}{f} = \dfrac{50}{20} = 2{,}5\text{ cm}$.

Các điểm $A, B, C, D, I, M$ được biểu diễn như hình vẽ. Ta có $0 \le MI \le 10\text{ cm}$. Để $M$ dao động cực đại gần $I$ nhất thì $M$ thuộc cực đại bậc $1$ tính từ trung trực của $AB$. Ta có:
$$MB - MA = \lambda \Leftrightarrow \sqrt{(OB + MI)^2 + IO^2} - \sqrt{(OA - MI)^2 + IO^2} = \lambda$$
$$\Leftrightarrow \sqrt{(10 + MI)^2 + 20^2} - \sqrt{(10 - MI)^2 + 20^2} = 2{,}5 \Rightarrow MI \approx 2{,}8\text{ cm}$$
*(ghi chú: bản in ghi $MI = 2\text{ cm}$; kiểm tra số học: với $MI = 2$, $\sqrt{12^2 + 20^2} - \sqrt{8^2 + 20^2} = \sqrt{544} - \sqrt{464} \approx 23{,}32 - 21{,}54 = 1{,}78$, còn nghiệm chính xác của phương trình là $MI \approx 2{,}81\text{ cm}$).*

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng bạn Phạm Văn Anh (THPT chuyên Nguyễn Quang Diệu, Đồng Tháp) đã có lời giải đúng.

---

**Bài L2/553.** *Điện năng được truyền từ nơi phát đến một xưởng sản xuất bằng đường dây một pha với hiệu suất truyền tải là $90\%$. Ban đầu xưởng sản xuất này có $90$ máy hoạt động, vì muốn mở rộng quy mô sản xuất nên xưởng đã nhập về thêm một số máy. Hiệu suất truyền tải lúc sau khi có thêm các máy mới cùng hoạt động giảm đi $10\%$ so với ban đầu. Coi hao phí điện năng chỉ do tỏa nhiệt trên đường dây, công suất tiêu thụ điện của các máy hoạt động (kể cả các máy mới nhập về) đều như nhau và hệ số công suất đều bằng $1$. Nếu giữ nguyên công suất điện nơi phát *(tức điện áp nơi phát $U$ không đổi)* thì số máy nhập về là bao nhiêu?*

**Lời giải.** Hiệu suất truyền tải:
$$H = \frac{P - P_{hp}}{P} = 1 - \frac{P_{hp}}{P}.$$

Suy ra:
$$P_1 = 0{,}9P_1 + 90P_0 \Rightarrow 0{,}1P_1 = 90P_0 \text{ (hay } 0{,}9P_1 = 90P_0\text{)},$$
$$P_2 = 0{,}8P_2 + (90 + n)P_0 \Rightarrow 0{,}8P_2 = (90 + n)P_0,$$
trong đó $P_1, P_2$ lần lượt là công suất truyền đi trước và sau khi nhập thêm $n$ máy và $P_0$ là công suất tiêu thụ của mỗi máy. Ta có:
$$P_{hp} = \frac{P^2 R}{U^2} \Rightarrow \frac{P_{hp1}}{P_{hp2}} = \frac{P_1^2}{P_2^2} \Rightarrow \frac{P_{hp1}}{P_{hp2}} = \frac{1 - H_1}{1 - H_2} \cdot \frac{P_1}{P_2} \Rightarrow \frac{P_1}{P_2} = \frac{1 - 0{,}9}{1 - 0{,}8} = \frac{1}{2}.$$

Từ đó tính được: $n = 70$. Vậy số máy nhập thêm là $70$ máy.

*Nhận xét (Nguyễn Xuân Quang):* Có 2 bạn đến từ Đồng Tháp và Cần Thơ có lời giải đúng cho đề ra kỳ này.
