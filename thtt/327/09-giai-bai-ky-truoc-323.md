---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 323)"
slug: "09-giai-bai-ky-truoc-323"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 327
month: "09"
year: 2004
magazine_pages: "14–19"
pages: "14–19"
lang: vi
permalink: /thtt/327/09-giai-bai-ky-truoc-323/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/323 (Lớp 6)

*So sánh $\dfrac{1}{16}$ với tổng $A$ gồm 11 số hạng sau:*

$$A = \frac{1}{5^2} + \frac{2}{5^3} + \dots + \frac{n}{5^{n+1}} + \dots + \frac{11}{5^{12}}.$$

**Lời giải** *(của nhiều bạn)*. Ta có:

$$A = \frac{1}{5^2} + \frac{2}{5^3} + \dots + \frac{10}{5^{11}} + \frac{11}{5^{12}} \quad (1)$$

suy ra

$$5A = \frac{1}{5} + \frac{2}{5^2} + \frac{3}{5^3} + \dots + \frac{10}{5^{10}} + \frac{11}{5^{11}} \quad (2)$$

Trừ theo từng vế (2) cho (1) được:

$$4A = \frac{1}{5} + \frac{1}{5^2} + \frac{1}{5^3} + \dots + \frac{1}{5^{11}} - \frac{11}{5^{12}}$$

Tính $B = \dfrac{1}{5} + \dfrac{1}{5^2} + \dfrac{1}{5^3} + \dots + \dfrac{1}{5^{11}}$ (3). Ta có $5B = 1 + \dfrac{1}{5} + \dfrac{1}{5^2} + \dots + \dfrac{1}{5^{10}}$ (4).

Trừ theo từng vế (4) cho (3) được $4B = 1 - \dfrac{1}{5^{11}}$. Do đó $B = \dfrac{1}{4} - \dfrac{1}{4 \cdot 5^{11}}$.

Vậy $4A = B - \dfrac{11}{5^{12}} = \dfrac{1}{4} - \dfrac{1}{4 \cdot 5^{11}} - \dfrac{11}{5^{12}} < \dfrac{1}{4}$. Suy ra $A < \dfrac{1}{16}$.

**Nhận xét.** 1) Cũng với cách làm trên, một số bạn đã chứng minh bài toán tổng quát: *"Với $a, n$ là hai số nguyên dương, $a > 1$, thì $A = \dfrac{1}{a^2} + \dfrac{2}{a^3} + \dots + \dfrac{n}{a^{n+1}} < \dfrac{1}{(a - 1)^2}$."*

2) Nhiều bạn ở Phú Thọ, Nam Định, Nghệ An, Hà Tĩnh, Gia Lai, Khánh Hòa, Bình Định có lời giải tốt.

*Trần Hữu Nam*

---

### Bài T2/323 (Lớp 7)

*Chứng minh rằng $\dfrac{a}{2a + b + c} + \dfrac{b}{2b + c + a} + \dfrac{c}{2c + a + b} \le \dfrac{3}{4}$, trong đó $a, b, c$ là các số dương.*

**Lời giải.** Đặt $x = 2a + b + c$, $y = 2b + c + a$, $z = 2c + a + b$ thì $x + y + z = 4(a + b + c) = 4(x - a) = 4(y - b) = 4(z - c)$ suy ra $3x - (y + z) = 4a$, $3y - (z + x) = 4b$, $3z - (x + y) = 4c$.

Từ đó với $T = \dfrac{a}{2a + b + c} + \dfrac{b}{2b + c + a} + \dfrac{c}{2c + a + b}$, ta có:

$$4T = \frac{3x - (y + z)}{x} + \frac{3y - (z + x)}{y} + \frac{3z - (x + y)}{z} = 9 - \left(\frac{y}{x} + \frac{x}{y}\right) - \left(\frac{z}{x} + \frac{x}{z}\right) - \left(\frac{z}{y} + \frac{y}{z}\right)$$

Áp dụng BĐT $\dfrac{x}{y} + \dfrac{y}{x} \ge 2$ với các số dương $x, y$ tùy ý ta được $4T \le 9 - 6 \Rightarrow T \le \dfrac{3}{4}$ (đpcm).

Đẳng thức xảy ra khi $x = y = z \iff a = b = c$.

**Nhận xét.** 1) Nhiều bạn giải bài trên bằng cách sử dụng BĐT $(x + y + z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9$.

2) Nhiều bạn đã chỉ ra rằng: không yêu cầu các số $a, b, c$ phải nguyên và chiều của bất đẳng thức phải là $T \le 3/4$ như đã sửa ở đề bài lần này. Một số bạn giả sử $a \ge b \ge c$ là sai vì vai trò $a, b, c$ ở đây chỉ là hoán vị vòng quanh nên không thể sắp thứ tự tùy ý.

3) Bạn *Lê Thị Hạnh*, 7A5, THCS Quang Trung, TP Thanh Hóa đã giải bài toán tổng quát: Chứng minh rằng

$$\frac{a_1}{ka_1 + a_2 + \dots + a_n} + \frac{a_2}{ka_2 + a_3 + \dots + a_n + a_1} + \dots + \frac{a_n}{ka_n + a_1 + a_2 + \dots + a_{n-1}} \le \frac{n}{n + k - 1}$$

trong đó $k, n$ là các số nguyên ($n \ge 1, k \ge 2$) và $a_i$ ($i = 1, 2, \dots, n$) là các số dương.

*Việt Hải*

---

### Bài T3/323

*Tìm phần nguyên của tổng $A$ gồm 50 số hạng:*

$$A = \frac{1}{\sqrt{1} + \sqrt{2}} + \frac{1}{\sqrt{3} + \sqrt{4}} + \dots + \frac{1}{\sqrt{2n - 1} + \sqrt{2n}} + \dots + \frac{1}{\sqrt{99} + \sqrt{100}}$$

**Lời giải.** Dễ thấy

$$1 > \frac{1}{\sqrt{1} + \sqrt{2}} > \frac{1}{\sqrt{2} + \sqrt{3}} > \frac{1}{\sqrt{3} + \sqrt{4}} > \frac{1}{\sqrt{4} + \sqrt{5}} > \dots \quad (1)$$

Do đó

$$2A > \frac{1}{\sqrt{1} + \sqrt{2}} + \frac{1}{\sqrt{2} + \sqrt{3}} + \frac{1}{\sqrt{3} + \sqrt{4}} + \dots + \frac{1}{\sqrt{99} + \sqrt{100}} + \frac{1}{\sqrt{101} + \sqrt{100}}$$
$$= (\sqrt{2} - 1) + (\sqrt{3} - \sqrt{2}) + \dots + (\sqrt{100} - \sqrt{99}) + (\sqrt{101} - \sqrt{100}) = \sqrt{101} - 1 > 9$$

Suy ra $A > 4{,}5$ (2).

Tương tự, sử dụng (1), ta có

$$2A < 1 + \frac{1}{\sqrt{1} + \sqrt{2}} + \frac{1}{\sqrt{2} + \sqrt{3}} + \frac{1}{\sqrt{3} + \sqrt{4}} + \dots + \frac{1}{\sqrt{99} + \sqrt{100}}$$
$$= 1 + (\sqrt{2} - 1) + (\sqrt{3} - \sqrt{2}) + \dots + (\sqrt{100} - \sqrt{99}) = \sqrt{100} = 10$$

Suy ra $A < 5$ (3).

Từ (2) và (3) ta thu được $4{,}5 < A < 5$ hay phần nguyên của $A$ bằng $4$.

*Nguyễn Văn Mậu*

---

### Bài T4/323

*Chứng minh rằng $\dfrac{a}{\sqrt[3]{b^3 + c^3}} + \dfrac{b}{\sqrt[3]{c^3 + a^3}} + \dfrac{c}{\sqrt[3]{a^3 + b^3}} < 2\sqrt[3]{4}$, trong đó $a, b, c$ là độ dài ba cạnh của một tam giác.*

**Lời giải.** Ta có $b^3 + c^3 \ge \dfrac{1}{4}(b + c)^3$. Thật vậy, sử dụng hằng đẳng thức, ta dễ dàng thấy rằng bất đẳng thức này tương đương với bất đẳng thức đúng $(b - c)^2(b + c) \ge 0$. Tương tự, ta có $c^3 + a^3 \ge \dfrac{1}{4}(c + a)^3$ và $a^3 + b^3 \ge \dfrac{1}{4}(a + b)^3$. Gọi $A$ là vế trái của BĐT cần chứng minh, ta suy ra:

$$A \le \sqrt[3]{4}\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right)$$

Trong một tam giác, tổng hai cạnh lớn hơn cạnh còn lại, do đó ta có:

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} = \frac{2a}{2(b + c)} + \frac{2b}{2(c + a)} + \frac{2c}{2(a + b)} < \frac{2a}{b + c + a} + \frac{2b}{c + a + b} + \frac{2c}{a + b + c} = 2$$

Từ đó suy ra điều phải chứng minh.

*Phan Doãn Thoại*

---

### Bài T5/323

*Cho tứ giác lồi $ABCD$. Trên các đường thẳng $BC, AD$ lấy các điểm $E, F$ theo thứ tự sao cho $AE \parallel CD, CF \parallel AB$. Chứng minh rằng tứ giác $ABCD$ ngoại tiếp khi và chỉ khi tứ giác $AECF$ ngoại tiếp.*

**Lời giải.** Trước hết ta chứng minh Bổ đề sau:

*Tứ giác $ABCD$ có các cạnh đối $AB$ và $CD$ kéo dài cắt nhau tại $K$, các cạnh $BC$ và $AD$ kéo dài cắt nhau tại $L$. Khi đó các điều kiện sau là tương đương:*

a) Tứ giác $ABCD$ ngoại tiếp.
b) $BK + BL = DK + DL$.
c) $AK + CL = AL + CK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/gbkt-t5-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề về tứ giác ngoại tiếp ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

- *Chứng minh a) $\Rightarrow$ b).* Giả sử có đường tròn tiếp xúc với các cạnh của tứ giác tại $E, F, G, H$ (h. 1). Ta có:

$$BK + BL = (KE - BE) + (BF + FL) = (KG - BF) + (BF + HL) = KG + HD + DL = KG + DL + DG = DK + DL.$$

- *Chứng minh b) $\Rightarrow$ a).* Giả sử có $BK + BL = DK + DL$ (1). Vẽ đường tròn $(O)$ nội tiếp $\triangle AKD$. Từ $L$ vẽ tiếp tuyến với $(O)$, cắt $AK$ tại $B'$. Theo chứng minh trên ta có $B'K + B'L = DK + DL$ (2). Từ (1) và (2) suy ra $|BK - B'K| = |B'L - BL| \Rightarrow BB' = |B'L - BL| \Rightarrow B \equiv B'$. Chứng tỏ tứ giác $ABCD$ ngoại tiếp.
- Tương tự ta chứng minh được a) $\iff$ c).

Trở lại bài toán của chúng ta.

- Nếu $ABCD$ có một hoặc cả hai cặp cạnh đối song song: Kiểm tra trực tiếp, dễ dàng thấy rằng $ABCD$ ngoại tiếp khi và chỉ khi $AECF$ ngoại tiếp.
- Xét trường hợp $ABCD$ có các cặp cạnh đối không song song. Giả sử $AB$ cắt $CD$ tại $K$, $AD$ cắt $BC$ tại $L$, $AE$ cắt $CF$ tại $M$ (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/gbkt-t5-h2.svg' | relative_url }}" alt="Hình 2 — Áp dụng bổ đề cho tứ giác AECF">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $ABCD$ ngoại tiếp $\iff AK + CL = AL + CK$ ((a) $\iff$ (c)) $\iff CM + CL = AL + AM$ ($AMCK$ là hình bình hành) $\iff AECF$ ngoại tiếp (áp dụng bổ đề đối với tứ giác $AECF$, a) $\iff$ b)).

*Nguyễn Xuân Bình*

---

### Bài T6/323

*Chứng minh rằng $a^{\log_b c} + b^{\log_c a} + c^{\log_a b} \ge 3\sqrt[3]{abc}$ (1), trong đó $a, b, c$ là các số lớn hơn 1.*

**Lời giải.** Từ giả thiết $a, b, c$ lớn hơn 1 suy ra $\log_b c > 0, \log_c b > 0$. Áp dụng bất đẳng thức Cô-si cho hai số dương ta nhận được:

$$a^{\log_b c} + b^{\log_c a} = a^{\log_b c} + b^{\log_c b \cdot \log_b a} = a^{\log_b c} + a^{\log_c b} \ge 2 \cdot a^{\frac{\log_b c + \log_c b}{2}} \ge 2 \cdot a^{\sqrt{\log_b c \cdot \log_c b}} = 2a.$$

Tương tự $b^{\log_c a} + c^{\log_a b} \ge 2b$, $c^{\log_a b} + a^{\log_b c} \ge 2c$. Cộng theo từng vế ba bất đẳng thức trên ta có:

$$a^{\log_b c} + b^{\log_c a} + c^{\log_a b} \ge a + b + c \quad (2)$$

Dùng bất đẳng thức Cô-si cho ba số dương $a, b, c$ được $a + b + c \ge 3\sqrt[3]{abc}$ (3). Từ hai BĐT (2), (3) suy ra BĐT (1). Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nguyễn Minh Đức*

---

### Bài T7/323

*Chứng minh rằng với tam giác nhọn $ABC$ ta có:*

$$\frac{1}{3}(\cos 3A + \cos 3B) + \cos A + \cos B + \cos C \ge \frac{5}{6}.$$

**Lời giải** *(của bạn Trần Văn Thiện, 12C5, THPT Như Thanh, Thanh Hóa)*. Vì $\triangle ABC$ nhọn nên $\cos A, \cos B, \cos C$ dương. Áp dụng BĐT Cô-si cho ba số dương ta có:

$$\frac{4}{3}\cos^3 A + \frac{1}{12} = \frac{2}{3}\cos^3 A + \frac{2}{3}\cos^3 A + \frac{1}{12} \ge 3\sqrt[3]{\left(\frac{2}{3}\cos^3 A\right)^2 \frac{1}{12}} = \cos^2 A$$

Tương tự, ta có $\dfrac{4}{3}\cos^3 B + \dfrac{1}{12} \ge \cos^2 B$. Vậy:

$$\frac{4}{3}(\cos^3 A + \cos^3 B) + \frac{1}{6} \ge \cos^2 A + \cos^2 B \quad (1)$$

Mặt khác, $\cos C > 0$; $\cos(A - B) \le 1$. Suy ra:

$$\cos C \ge \cos C \cos(A - B) = -\cos(A + B)\cos(A - B) = -\frac{1}{2}(\cos 2A + \cos 2B)$$
$$= -\frac{1}{2}(2\cos^2 A + 2\cos^2 B - 2) = -\cos^2 A - \cos^2 B + 1 \quad (2)$$

Từ (1), (2) suy ra $\dfrac{4}{3}(\cos^3 A + \cos^3 B) + \cos C \ge \dfrac{5}{6}$.

Chú ý rằng $4\cos^3 A = \cos 3A + 3\cos A$; $4\cos^3 B = \cos 3B + 3\cos B$, ta có:

$$\frac{1}{3}(\cos 3A + \cos 3B) + \cos A + \cos B + \cos C \ge \frac{5}{6}.$$

Đẳng thức xảy ra $\iff \begin{cases} \frac{2}{3}\cos^3 A = \frac{1}{12} \\ \frac{2}{3}\cos^3 B = \frac{1}{12} \\ \cos(A - B) = 1 \end{cases} \iff A = B = 60^\circ \iff \triangle ABC \text{ đều.}$

*Nguyễn Minh Hà*

---

### Bài T8/323

*Trong không gian cho một đường thẳng $d$ cố định và một điểm $A$ cố định không thuộc $d$. Một góc vuông $xMy$ có cạnh $Mx$ luôn đi qua điểm $A$ còn cạnh $My$ luôn cắt và vuông góc với $d$. Tìm quỹ tích của điểm $M$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/gbkt-t8.svg' | relative_url }}" alt="Hình vẽ bài T8/323 — Quỹ tích điểm M là mặt trụ tròn xoay">
  <figcaption>Quỹ tích điểm M là mặt trụ tròn xoay</figcaption>
</figure>

**Lời giải.** Vì điểm $A$ và đường thẳng $d$ ($A \notin d$) cố định nên mặt phẳng $(\alpha)$ đi qua $A$ vuông góc với $d$ cũng cố định. Gọi $B$ là giao điểm của $(\alpha)$ và $d$, $My$ cắt $d$ tại $D$ và $P$ là hình chiếu (vuông góc) của điểm $M$ trên $(\alpha)$. Thế thì $MPBD$ là hình thang vuông nên $MD \perp d \iff PB \parallel MD$. Và do đó, theo định lí ba đường vuông góc: $MA \perp MD \iff MA \perp PB \iff PA \perp PB \iff P$ thuộc đường tròn $(\gamma)$ đường kính $AB$ trong mặt phẳng $(\alpha) \iff$ đường thẳng $MP$ là đường sinh của *mặt trụ tròn xoay $\mathscr{T}$ nhận $(\gamma)$ làm đường tròn chuẩn và đường thẳng $d$ là một đường sinh thẳng của nó*.

Tóm lại, với các điểm $A, B, D, P$ xác định như trên ta đi đến kết luận:

$$\begin{cases} Mx \perp My \\ A \in Mx,\; My \perp d \end{cases} \iff \begin{cases} PA \perp PB \\ MP \perp \alpha,\; \alpha \perp d \end{cases} \iff \text{Quỹ tích của } P \text{ là } (\gamma) \subset \alpha \iff \text{Quỹ tích của điểm } M \text{ là } \mathscr{T}.$$

*Nhận xét.* Trong lời giải trên ta đã chứng minh gộp hai phần thuận và đảo nhờ định lí ba đường vuông góc bao gồm cả điều kiện cần và đủ. Bạn *La Văn Thịnh*, 12A1, THPT Hiệp Hòa II, Bắc Giang có nhận xét đúng rằng bài toán trên đây là bài số 6 của Đề thi chọn học sinh giỏi toán Quốc gia năm 1975.

*Nguyễn Đăng Phất*

---

### Bài L1/323

*Khối lăng trụ $L$ với khối lượng $m_1 = 10\text{ kg}$ có thiết diện thẳng là tam giác đều $ABC$. Khối trụ $T$ có khối lượng là $m_2 = 5\text{ kg}$. Các vật được kê như hình vẽ (cạnh $AC$ thẳng đứng). Hệ số ma sát giữa vật $L$ với sàn, vật $T$ với sàn đều bằng $k_1$. Hệ số ma sát giữa vật $L$ với vật $T$ là $k_2$. Cho $CD = \frac{2}{3}CB$. Tìm $k_1, k_2$ và áp lực ở mọi chỗ tiếp xúc.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/gbkt-l1.svg' | relative_url }}" alt="Hình vẽ bài L1/323 — Phân tích lực tác dụng lên khối lăng trụ L và khối trụ T">
  <figcaption>Hình bài L1/323</figcaption>
</figure>

**Lời giải.** $L$ chịu tác dụng của 5 lực: trọng lực $\vec{P}_1$ ($P_1 = m_1g$), các phản lực $\vec{R}_1$ (của sàn), $\vec{Q}_1$ (của $T$), các lực ma sát $\vec{f}_1$ (tại $C$) và $\vec{f}'_1$ (tại $D$) chống lại sự trượt của $L$ sang trái. $T$ chịu tác dụng của 5 lực: trọng lực $\vec{P}_2$ ($P_2 = m_2g$), phản lực $\vec{R}_2$ (của sàn), $\vec{Q}_2$ (của $L$), các lực ma sát $\vec{f}_2$ (tại $M$) và $\vec{f}'_2$ (tại $D$). Áp dụng điều kiện cân bằng cho khối lăng trụ $L$, chiếu phương trình tổng các lực lên hai trục $Ox, Oy$ và xét phương trình mômen lực đối với $C$, ta có:

$$100 = R_1 + 0{,}866 Q_1 + 0{,}5 k_2 Q_1 \quad (1)$$
$$k_1 R_1 + 0{,}866 k_2 Q_1 = 0{,}5 Q_1 \quad (2)$$
$$P_1 \cdot \frac{a\sqrt{3}}{2} \cdot \frac{1}{3} - Q_1 \cdot \frac{2}{3}a = 0 \quad (3)$$

Tương tự với khối trụ $T$, ta có:

$$R_2 = 87{,}5 + 21{,}7 k_2 \quad (4); \qquad 21{,}7 = k_1 R_2 + 37{,}5 k_2 \quad (5); \qquad f_2 R - f'_2 R = 0 \quad (6).$$

Từ (1), (2), (3), (4), (5) và (6) tìm được:

$$k_1 = 0{,}123; \quad k_2 = 0{,}267; \quad N_C = R_1 = 56{,}7\text{ (N)}; \quad N_D = Q_1 = Q_2 = 43{,}3\text{ (N)}; \quad N_M = R_2 = 93{,}3\text{ (N)}.$$

*Mai Anh*

---

### Bài L2/323

*Một ống hình trụ thẳng đứng có thể tích $V$. Ở phía dưới một pittông nhẹ có một lượng khí hêli ở nhiệt độ $T_0$. Pittông nằm ở vị trí cân bằng chia ống thành hai nửa bằng nhau (xem hình vẽ). Ở phía trên có làm hai vấu để pittông không bật ra khỏi ống. Người ta đun nóng khí từ từ đến khi nhiệt độ khí hêli là $3T_0$. Hỏi khí hêli đã nhận được một nhiệt lượng là bao nhiêu? Bỏ qua ma sát giữa pittông và thành ống. Áp suất khí quyển bên ngoài là $P_0$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/gbkt-l2.svg' | relative_url }}" alt="Hình vẽ bài L2/323 — Ống hình trụ đựng khí hêli có pittông và hai vấu">
  <figcaption>Hình bài L2/323</figcaption>
</figure>

**Lời giải.** Khi pittông ở vị trí cân bằng chia ống làm 2 phần bằng nhau, nên khí có các thông số là $\dfrac{V}{2}, T_0, p_0 \Rightarrow$ số mol khí hêli là:

$$n = \frac{p_0 V}{2RT_0}\text{ mol.}$$

Trong giai đoạn đầu khi pittông chưa chạm vào vấu, thì biến đổi đẳng áp. Khi bắt đầu chạm vấu, khí có nhiệt độ: $T_1 = \dfrac{V}{V/2}T_0 = 2T_0$.

Trong quá trình này, nhiệt lượng truyền cho khí làm giãn nở sinh công và làm tăng nội năng của khí. Theo nguyên lí I nhiệt động lực học:

$$Q_1 = A + \Delta U = p_0 \frac{V}{2} + n \cdot C_v T_0.$$

Vì hêli là khí đơn nguyên tử nên $C_v = \dfrac{3R}{2} \Rightarrow$

$$Q_1 = \frac{p_0 V}{2} + \frac{p_0 V}{2RT_0} \cdot \frac{3R}{2}T_0 = \frac{p_0 V}{2} + \frac{3p_0 V}{4} = \frac{5}{4}p_0 V.$$

Tiếp theo, khi pittông đã chạm vào vấu, bị vấu giữ lại, làm cho thể tích khí không thay đổi. Trong quá trình này, khí không sinh công nên nhiệt lượng truyền cho khí chuyển thành nội năng của khí:

$$Q_2 = n C_v T_0 = \frac{p_0 V}{2RT_0} \cdot \frac{3}{2}RT_0 = \frac{3}{4}p_0 V.$$

Vậy nhiệt lượng tổng cộng mà khí nhận được trong toàn bộ quá trình là:

$$Q = Q_1 + Q_2 = 2p_0 V.$$

*Mai Anh*
