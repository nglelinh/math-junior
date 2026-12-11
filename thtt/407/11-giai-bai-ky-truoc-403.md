---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 403)"
slug: "11-giai-bai-ky-truoc-403"
section: "Giải bài kì trước"
author: "Ban Biên tập & Cộng tác viên THTT"
issue: 407
month: "05"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/407/11-giai-bai-ky-truoc-403/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/photos/header-giai-bai.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/403

*Xét tổng gồm $2008$ số hạng*

$$S = \frac{5}{1 \cdot 2 \cdot 3} + \frac{8}{2 \cdot 3 \cdot 4} + \frac{11}{3 \cdot 4 \cdot 5} + \dots + \frac{6026}{2008 \cdot 2009 \cdot 2010}.$$

*Hãy so sánh $S$ với $2$.*

**Lời giải.** Số hạng tổng quát có dạng $\dfrac{3n + 2}{n(n + 1)(n + 2)}$ với $n = 1, 2, 3, \dots, 2008$. Ta tách

$$\frac{3n + 2}{n(n + 1)(n + 2)} = \frac{2(n + 1) + n}{n(n + 1)(n + 2)} = \frac{2}{n(n + 2)} + \frac{1}{(n + 1)(n + 2)} = \frac{1}{n} - \frac{1}{n + 2} + \frac{1}{n + 1} - \frac{1}{n + 2}$$

$$\Rightarrow \frac{3n + 2}{n(n + 1)(n + 2)} = \frac{1}{n} + \frac{1}{n + 1} - \frac{2}{n + 2}.$$

Cho $n = 1, 2, \dots, 2008$ rồi cộng lại, ta thu được

$$S = \left(1 + \frac{1}{2} - \frac{2}{3}\right) + \left(\frac{1}{2} + \frac{1}{3} - \frac{2}{4}\right) + \dots + \left(\frac{1}{2008} + \frac{1}{2009} - \frac{2}{2010}\right) = 2 - \frac{1}{2009} - \frac{1}{1005} < 2.$$

Vậy $S < 2$. $\blacksquare$

*Nhận xét (Việt Hải):* Nhiều bạn ở các tỉnh Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Ngãi, Bình Định, Phú Yên, Hậu Giang gửi lời giải tốt (tiêu biểu: Lê Huyền Trâm, Hoàng Bảo Long, Trương Mai Ngọc, Cao Thị Anh Ngọc, Nguyễn Thị Hạ Vy, Nguyễn Trọng Khiêm, Trương Thị Hồng Lam, Trần Xuân Yến...).

### Bài T2/403

*Cho tam giác $ABC$ có $\widehat{BAC} = 50^\circ$, $\widehat{ABC} = 72^\circ$. Về phía ngoài tam giác $ABC$, dựng tam giác $BDC$ sao cho $\widehat{CBD} = 28^\circ$, $\widehat{BCD} = 22^\circ$. Tính số đo góc $\widehat{ADB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/11-t2-403.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/403">
</figure>

**Lời giải.** Gọi $O$ là giao điểm ba đường trung trực của tam giác $ABC$ (do $\triangle ABC$ nhọn nên $O$ nằm trong tam giác). Đặt $\widehat{OBC} = \widehat{OCB} = x$, $\widehat{OBA} = \widehat{OAB} = y$, $\widehat{OAC} = \widehat{OCA} = z$.

Ta có hệ $2x + 2y + 2z = 180^\circ$, $x + y = 72^\circ$, $x + z = 58^\circ$, $y + z = 50^\circ$, giải ra $x = 40^\circ$, $y = 32^\circ$, $z = 18^\circ$. Từ đó $\widehat{BOA} = 116^\circ$, và

$$\widehat{OBD} = 40^\circ + 28^\circ = 68^\circ, \qquad \widehat{OCD} = 40^\circ + 22^\circ = 62^\circ \qquad (*)$$

Mặt khác, $\widehat{BDC} = 180^\circ - 28^\circ - 22^\circ = 130^\circ \quad (1)$.

Ta chứng minh $OD = OB = OC = OA$:
- Nếu $OD > OB = OC$, thì $\widehat{ODB} < \widehat{OBD}$ và $\widehat{ODC} < \widehat{OCD}$, suy ra $\widehat{BDC} < \widehat{OBD} + \widehat{OCD} = 130^\circ$, mâu thuẫn $(1)$.
- Nếu $OD < OB = OC$, tương tự suy ra $\widehat{BDC} > 130^\circ$, mâu thuẫn $(1)$.

Vậy $OD = OB = OC = OA$. Do đó $\widehat{ODB} = \widehat{OBD} = 68^\circ$, $\widehat{BOD} = 44^\circ$, suy ra $\widehat{AOD} = \widehat{BOA} + \widehat{BOD} = 116^\circ + 44^\circ = 160^\circ$. Vì $\triangle AOD$ cân tại $O$ nên $\widehat{ODA} = 10^\circ$. Cuối cùng,

$$\widehat{ADB} = \widehat{ODB} - \widehat{ODA} = 68^\circ - 10^\circ = 58^\circ. \quad \blacksquare$$

*Nhận xét (Nguyễn Xuân Bình):* Thực chất bài toán là chứng minh tứ giác $ABDC$ nội tiếp khi $\widehat{A} + \widehat{D} = 180^\circ$ (khi đó luôn có $\widehat{ADB} = \widehat{ACB}$). Có ít bạn giải bằng kiến thức thuần lớp 7.

### Bài T3/403

*Tìm các số nguyên $x, y$ thỏa mãn $x^2 + y^2 = (x - y)(xy + 2) + 9 \quad (1)$.*

**Lời giải.** Đặt $a = x - y$, $b = xy$ ($a, b \in \mathbb{Z}$). Phương trình $(1)$ trở thành

$$a^2 + 2b = a(b + 2) + 9 \Leftrightarrow (a - 2)(a - b) = 9 \qquad (2)$$

Xét $6$ cặp ước nguyên của $9$:
1. $a - 2 = 9, \; a - b = 1 \Rightarrow a = 11, \; b = 10 \Rightarrow x - y = 11, \; xy = 10$ (vô nghiệm nguyên).
2. $a - 2 = 3, \; a - b = 3 \Rightarrow a = 5, \; b = 2 \Rightarrow x - y = 5, \; xy = 2$ (vô nghiệm nguyên).
3. $a - 2 = 1, \; a - b = 9 \Rightarrow a = 3, \; b = -6 \Rightarrow x - y = 3, \; xy = -6$ (vô nghiệm).
4. $a - 2 = -1, \; a - b = -9 \Rightarrow a = 1, \; b = 10 \Rightarrow x - y = 1, \; xy = 10$ (vô nghiệm nguyên).
5. $a - 2 = -3, \; a - b = -3 \Rightarrow a = -1, \; b = 2 \Rightarrow x - y = -1, \; xy = 2 \Rightarrow (x; y) \in \{(1; 2), (-2; -1)\}$.
6. $a - 2 = -9, \; a - b = -1 \Rightarrow a = -7, \; b = -6 \Rightarrow x - y = -7, \; xy = -6 \Rightarrow (x; y) \in \{(-1; 6), (-6; 1)\}$.

Vậy phương trình có $4$ nghiệm nguyên $(x; y)$ là $(1; 2)$, $(-2; -1)$, $(-1; 6)$ và $(-6; 1)$. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Có thể viết trực tiếp $(1) \Leftrightarrow (x - y - 2)(x - y - xy) = 9$. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi (tiêu biểu: Đại Thị Hoàng Yến, Vũ Thị Quỳnh Anh, Nguyễn Sơn Hải, Tạ Thị Thúy Hường, Lại Thái Sơn, Nguyễn Chiến Công, Lê Hồng Đức, Trần Minh Đức, Tống Thành Nguyện...).

### Bài T4/403

*Cho các số $a, b, c, d \in [0; 1]$ và $x, y, z, t \in \left[0; \dfrac{1}{2}\right]$ thỏa mãn $a + b + c + d = x + y + z + t = 1$. Chứng minh rằng*

$$ax + by + cz + dt \ge 54abcd.$$

**Lời giải.** Ta có $t = 1 - x - y - z$ và $\dfrac{1}{2} - x \ge 0$, $\dfrac{1}{2} - y \ge 0$. Không mất tính tổng quát, giả sử $0 \le a \le b \le c \le d \le 1$. Khi đó

$$ax + by + cz + dt = ax + by + cz + d(1 - x - y - z) = ax + by + d\left(\frac{1}{2} - x\right) + d\left(\frac{1}{2} - y\right) + (c - d)z$$

$$\ge ax + by + a\left(\frac{1}{2} - x\right) + b\left(\frac{1}{2} - y\right) = \frac{a + b}{2} \qquad (1)$$

Ta chứng minh tiếp $\dfrac{a + b}{2} \ge 54abcd \quad (2)$. Thật vậy, theo BĐT Cauchy cho hai số không âm:

$$\frac{a + b}{2} - 54abcd = \frac{1}{2}\big(a + b - 108abc(1 - a - b - c)\big) = \frac{1}{2}\big((a + b)(1 + 108abc) + 108abc^2 - 108abc\big)$$

$$\ge \frac{1}{2}\left(4\sqrt{ab} \cdot \sqrt{108abc} + 108abc^2 - 108abc\right) = 6ab\left(2\sqrt{3c} + 9c^2 - 9c\right).$$

Đặt $u = \sqrt{3c} \ge 0$, ta có $2\sqrt{3c} + 9c^2 - 9c = u^4 - 3u^2 + 2u = u(u - 1)^2(u + 2) \ge 0$. Do đó $(2)$ đúng. Kết hợp $(1)$ và $(2)$ suy ra đpcm. Đẳng thức xảy ra chẳng hạn khi $a = b = \dfrac{1}{6}$, $c = d = \dfrac{1}{3}$, $x = y = \dfrac{1}{2}$, $z = t = 0$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Ở bước $(2)$, nếu dùng BĐT Cauchy $3$ số thì $54abcd \le \dfrac{27}{2}(a + b)(1 - c - d)cd \le \dfrac{27}{2}(a + b)\left(\dfrac{1}{3}\right)^3 = \dfrac{a + b}{2}$ rất ngắn gọn. Các bạn có lời giải tốt: Trần Đại Tân, Phạm Trường Giang (Nam Định); Nguyễn Sơn Hải (Vĩnh Phúc); Nguyễn Chiến Công (Thanh Hóa).

### Bài T5/403

*Cho tam giác $ABC$ có $\widehat{BAC} = 45^\circ$. Hai đường cao $BD$ và $CE$ cắt nhau tại $H$. Gọi $I$ là trung điểm của $DE$. Chứng minh rằng đường thẳng $HI$ đi qua trọng tâm của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/11-t5-403.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T5/403">
</figure>

**Lời giải.** *(Theo bạn Minh Hoàng, 9A4, THCS Giấy Phong Châu, Phù Ninh, Phú Thọ).*

Xét trường hợp tam giác $ABC$ nhọn (trường hợp tù chứng minh tương tự; trường hợp vuông thì $H, I$ và trọng tâm cùng nằm trên trung tuyến ứng với góc vuông).

Kẻ $EM \perp AC$, $DN \perp AB$. Do $\widehat{BAC} = 45^\circ$, hai tam giác $ADB$ và $AEC$ vuông cân, nên $DN$ và $EM$ đồng thời là trung tuyến, suy ra $M, N$ là trung điểm $AC, AB$.

Gọi $O = DN \cap EM$. Tứ giác $EHDO$ có các cặp cạnh đối song song nên là hình bình hành; do đó $HO$ đi qua trung điểm $I$ của $ED$ và $EO = HD$. Mặt khác, các tam giác $NOE$ và $DHC$ vuông cân (vì $\widehat{NEO} = \widehat{HCD} = 45^\circ$) nên $HC = HD\sqrt{2} = EO\sqrt{2} = 2NO$.

Gọi $G = CN \cap HO$. Vì $NO \parallel CH$, theo hệ quả định lí Thales ta có $\dfrac{CG}{GN} = \dfrac{CH}{NO} = 2$. Mà $CN$ là trung tuyến của tam giác $ABC$ nên $G$ là trọng tâm tam giác $ABC$. Vậy $HI$ đi qua trọng tâm $G$. $\blacksquare$

*Nhận xét (Phan Thị Minh Nguyệt):* Điểm $O$ chính là tâm đường tròn ngoại tiếp và đường thẳng $HI$ là đường thẳng Euler của $\triangle ABC$. Các bạn có lời giải tốt đến từ Hưng Yên, Vĩnh Phúc, Hậu Giang, Nghệ An, Bắc Ninh, Thái Bình.

### Bài T6/403

*Giải phương trình $\sqrt{x} + \sqrt[4]{x} + 4\sqrt{17 - x} + 8\sqrt[4]{17 - x} = 34$.*

**Lời giải.** Điều kiện: $0 \le x \le 17$.

- **Cách 1 (BĐT Bunyakovsky):**

$$\sqrt{x} + 4\sqrt{17 - x} \le \sqrt{(1^2 + 4^2)(x + 17 - x)} = 17 \qquad (1)$$

$$\sqrt[4]{x} + 8\sqrt[4]{17 - x} \le \sqrt{(1^2 + 4^2)\left(\sqrt{x} + 4\sqrt{17 - x}\right)} \le \sqrt{17 \cdot 17} = 17 \qquad (2)$$

Cộng $(1)$ và $(2)$ suy ra vế trái $\le 34$. Dấu bằng xảy ra khi và chỉ khi $\dfrac{\sqrt{x}}{1} = \dfrac{\sqrt{17 - x}}{4} \Leftrightarrow x = 1$.

- **Cách 2 (BĐT Cauchy):**

$$\sqrt{x} \le \frac{x + 1}{2}, \quad 4\sqrt{17 - x} \le \frac{16 + (17 - x)}{2} = \frac{33 - x}{2},$$

$$\sqrt[4]{x} \le \frac{\sqrt{x} + 1}{2} \le \frac{x + 3}{4}, \quad 8\sqrt[4]{17 - x} \le 4 \cdot \frac{4 + \sqrt{17 - x}}{2} \le \frac{65 - x}{4}.$$

Cộng các BĐT trên ta cũng được vế trái $\le 34$, dấu bằng tại $x = 1$. Vậy phương trình có nghiệm duy nhất $x = 1$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Rất đông bạn đọc giải đúng; nhiều bạn nhỏ tuổi ở Vĩnh Phúc, Phú Thọ, Hà Nội, Thái Bình, Hà Nam, Bắc Ninh, Hà Tĩnh, Nghệ An, Bình Định cho lời giải gọn đẹp.

### Bài T7/403

*Một số được gọi là **số thú vị** nếu nó gồm $10$ chữ số đôi một khác nhau và chia hết cho $11111$. Hỏi có bao nhiêu số thú vị như thế?*

**Lời giải.** Viết số thú vị dưới dạng $n = \overline{a_1 a_2 a_3 a_4 a_5 b_1 b_2 b_3 b_4 b_5}$. Vì $n$ là hoán vị của $0, 1, \dots, 9$ nên tổng $10$ chữ số bằng $45 \;\vdots\; 9$, kéo theo $n \;\vdots\; 9$. Do $(9, 11111) = 1$, ta có $n \;\vdots\; 99999$.

Đặt $x = \overline{a_1 a_2 a_3 a_4 a_5}$ và $y = \overline{b_1 b_2 b_3 b_4 b_5}$. Khi đó $n = 10^5 x + y = 99999x + (x + y)$ chia hết cho $99999$, nên $(x + y) \;\vdots\; 99999$. Vì $0 < x + y < 2 \cdot 99999$, suy ra $x + y = 99999$.

Điều này tương đương với $a_k + b_k = 9$ cho mọi $k = 1, 2, 3, 4, 5$.

Tập $\{0, 1, \dots, 9\}$ chia duy nhất thành $5$ cặp có tổng bằng $9$: $(0; 9), (1; 8), (2; 7), (3; 6), (4; 5)$. Có $5!$ cách xếp $5$ cặp vào $5$ vị trí $k = 1, \dots, 5$, và với mỗi cặp có $2$ cách chọn $(a_k; b_k)$, tạo ra $5! \cdot 2^5$ dãy. Trong đó, do tính đối xứng của $10$ chữ số, số dãy bắt đầu bằng chữ số $0$ là $\dfrac{5! \cdot 2^5}{10} = 4! \cdot 2^4$.

Vậy số các số thú vị là $5! \cdot 2^5 - 4! \cdot 2^4 = 3456$ (số). $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Hà Nội, Nghệ An.

### Bài T8/403

*Cho đa giác lồi $A_1 A_2 \dots A_n$ ($n \ge 3$) nằm trong mặt phẳng $(P)$ và điểm $S$ nằm ngoài $(P)$. Mặt phẳng $(\alpha)$ cắt các cạnh $SA_1, SA_2, \dots, SA_n$ lần lượt tại $B_1, B_2, \dots, B_n$ sao cho*

$$\frac{SA_1}{SB_1} + \frac{SA_2}{SB_2} + \dots + \frac{SA_n}{SB_n} = a$$

*với $a > 0$ cho trước. Chứng minh rằng mặt phẳng $(\alpha)$ luôn đi qua một điểm cố định.*

**Lời giải.** Nhắc lại kết quả quen thuộc: với $n$ điểm $A_1, \dots, A_n \in (P)$ và các số thực $\alpha_1, \dots, \alpha_n$ có tổng khác $0$, tồn tại duy nhất điểm $M \in (P)$ sao cho $\sum_{i=1}^n \alpha_i \overrightarrow{MA_i} = \vec{0}$.

Áp dụng kết quả này, tồn tại duy nhất điểm $G \in (P)$ và điểm $I \in (\alpha)$ sao cho

$$\sum_{i=1}^n \overrightarrow{GA_i} = \vec{0} \qquad (1), \qquad \sum_{i=1}^n \left(\frac{SA_i}{SB_i}\right)\overrightarrow{IB_i} = \vec{0} \qquad (2)$$

Từ $(1)$ suy ra $\sum_{i=1}^n \overrightarrow{SA_i} = n\overrightarrow{SG}$, hay

$$\sum_{i=1}^n \left(\frac{SA_i}{SB_i}\right)\overrightarrow{SB_i} = n\overrightarrow{SG} \Leftrightarrow \sum_{i=1}^n \left(\frac{SA_i}{SB_i}\right)\left(\overrightarrow{SI} + \overrightarrow{IB_i}\right) = n\overrightarrow{SG}.$$

Kết hợp với $(2)$ và giả thiết $\sum \dfrac{SA_i}{SB_i} = a$, ta được

$$a\overrightarrow{SI} = n\overrightarrow{SG} \Leftrightarrow \overrightarrow{SI} = \frac{n}{a}\overrightarrow{SG} \qquad (3)$$

Vì $S$ và $G$ cố định nên $I$ cố định. Vậy $(\alpha)$ luôn đi qua điểm $I$ cố định. $\blacksquare$

*Nhận xét (Hồ Quang Vinh):* Nhiều bạn ở Phú Thọ, Bắc Ninh, Hải Dương, Nghệ An, Bình Định, Đà Nẵng, Bến Tre có lời giải đúng và gọn.

### Bài T9/403

*Hai đường tròn $\omega_1, \omega_2$ cắt nhau tại $A, B$. Đường thẳng $CD$ là tiếp tuyến chung của $\omega_1, \omega_2$ ($C \in \omega_1, D \in \omega_2$) sao cho $B$ gần $CD$ hơn $A$. Các giao điểm $E = CB \cap AD$, $F = DB \cap CA$, $N = EF \cap AB$; $K$ là hình chiếu vuông góc của $N$ lên $CD$.*
*a) Chứng minh rằng $\widehat{CAB} = \widehat{DAK}$.*
*b) Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle ACD$ và $H$ là trực tâm $\triangle KEF$. Chứng minh rằng $O, B, H$ thẳng hàng.*

**Lời giải.** Trước hết ta chứng minh bổ đề:

**Bổ đề.** *Cho tứ giác nội tiếp $ABCD$ có $AB \cdot CD = AD \cdot CB$. Nếu $M$ là trung điểm $BD$ thì $\widehat{MAB} = \widehat{CAD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/11-t9-403-h1.svg' | relative_url }}" alt="Hình 1 — Bổ đề tứ giác điều hòa">
  <figcaption>Hình 1</figcaption>
</figure>

*Chứng minh.* Theo định lí Ptolemy, $2AB \cdot CD = AB \cdot CD + AD \cdot CB = AC \cdot BD = 2AC \cdot BM$, suy ra $\dfrac{AB}{MB} = \dfrac{AC}{DC}$. Lại có $\widehat{ABM} = \widehat{ACD}$, nên $\triangle ABM \sim \triangle ACD$, suy ra $\widehat{MAB} = \widehat{CAD}$.

**Trở lại bài T9/403.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/11-t9-403-h2.svg' | relative_url }}" alt="Hình 2 — Bài T9/403">
  <figcaption>Hình 2</figcaption>
</figure>

**a)** Gọi $M = AB \cap CD$. Vì $CD$ là tiếp tuyến chung nên $MC^2 = MA \cdot MB = MD^2 \Rightarrow MC = MD \quad (1)$.

Hơn nữa $\dfrac{MC}{MB} = \dfrac{MA}{MC}$ và $\dfrac{MD}{MB} = \dfrac{MA}{MD} \quad (2)$, kéo theo $\triangle MCB \sim \triangle MAC$ và $\triangle MDB \sim \triangle MAD$. Do đó

$$\frac{CB}{AC} = \frac{CM}{AM}, \quad \frac{DB}{AD} = \frac{DM}{AM} \quad (3) \implies \frac{BC}{AC} = \frac{BD}{AD} \quad (4)$$

Lấy $L \in AK$ sao cho $LB \parallel NK$. Vì $(KA, KB, KN, KM)$ là chùm điều hòa nên $KM$ đi qua trung điểm của $LB$; mà $LB \perp KM$ nên $L$ đối xứng với $B$ qua $KM \quad (5)$. Từ $(4)$ và $(5)$ có $\dfrac{LC}{AC} = \dfrac{LD}{AD} \quad (6)$.

Mặt khác, $\widehat{BAC} = \widehat{BCD}$ và $\widehat{BAD} = \widehat{BDC}$, kết hợp $(5)$ suy ra $\widehat{CAD} + \widehat{CLD} = \widehat{BCD} + \widehat{BDC} + \widehat{CBD} = 180^\circ$, nên tứ giác $ACLD$ nội tiếp $(7)$. Từ $(6)$ và $(7)$, theo bổ đề ta có $\widehat{CAB} = \widehat{DAK}$.

**b)** Từ $(5)$ và $(7)$ suy ra $\widehat{KBD} = \widehat{KLD} = \widehat{KCF}$ và $\widehat{FAE} + \widehat{FBE} = \widehat{CAD} + \widehat{CBD} = 180^\circ$, nên các tứ giác $FBKC$ và $FBEA$ nội tiếp.

Vì $FBEA$ nội tiếp và $CD$ tiếp xúc $\omega_1$, ta có $\widehat{BEF} = \widehat{BAF} = \widehat{BCD}$, suy ra $CD \parallel EF \quad (8)$.

Vì $FBKC, FBEA$ nội tiếp và $O$ là tâm $(ACD)$, nên $\widehat{FKC} = \widehat{FBC} = \widehat{CAD} = \dfrac{1}{2}\widehat{COD} = 90^\circ - \widehat{OCK}$, suy ra $CO \perp KF$. Mà $EH \perp KF$ nên $CO \parallel EH \quad (9)$. Tương tự $DO \parallel FH \quad (10)$.

Từ $(8), (9), (10)$ suy ra hai tam giác $OCD$ và $HEF$ có các cạnh tương ứng song song (vị tự), nên $OH, CE, DF$ đồng quy tại $B$. Do đó $O, B, H$ thẳng hàng. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Nhiều bạn ở Phú Thọ, Hà Nội, Nam Định, Thái Bình, Ninh Bình, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bến Tre có lời giải tốt.

### Bài T10/403

*Cho dãy số $(x_n)$ xác định bởi $x_1 = 5$ và $x_{n+1} = \dfrac{x_n^{2010} + 3x_n + 16}{x_n^{2009} - x_n + 11}$ với mọi $n \ge 1$. Đặt $y_n = \displaystyle\sum_{i=1}^{n} \dfrac{1}{x_i^{2009} + 7}$. Tìm $\lim y_n$.*

**Lời giải.** Đặt $m = 2009$ và $f(x) = \dfrac{x^{m+1} + 3x + 16}{x^m - x + 11}$. Ta có

$$f(x) - 4 = \frac{x^m(x - 4) + 7(x - 4)}{x^m - x + 11} = \frac{(x - 4)(x^m + 7)}{(x^m + 7) - (x - 4)}.$$

Do đó với $x > 4$ thì

$$\frac{1}{f(x) - 4} = \frac{1}{x - 4} - \frac{1}{x^m + 7}.$$

Bằng quy nạp, chứng minh được $x_n > 4$ với mọi $n \ge 1$ và $5 = x_1 < x_2 < x_3 < \dots \to +\infty$, đồng thời

$$\frac{1}{x_i^m + 7} = \frac{1}{x_i - 4} - \frac{1}{x_{i+1} - 4}.$$

Suy ra

$$y_n = \sum_{i=1}^{n} \left(\frac{1}{x_i - 4} - \frac{1}{x_{i+1} - 4}\right) = \frac{1}{x_1 - 4} - \frac{1}{x_{n+1} - 4} = 1 - \frac{1}{x_{n+1} - 4} \to 1 \quad \text{khi } n \to +\infty.$$

Vậy $\lim_{n \to +\infty} y_n = 1$ *(lưu ý: dòng kết luận trên bản in tạp chí in nhầm thành $4$)*. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Bài toán quen thuộc, nhiều bạn ở Phú Thọ, Bắc Ninh, Hà Nội, Hưng Yên, Thanh Hóa, Nghệ An, Quảng Nam có lời giải tốt.

### Bài T11/403

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn*

$$f(f(x - y)) = f(x)f(y) + f(x) - f(y) - xy \qquad (1), \quad \forall x, y \in \mathbb{R}.$$

**Lời giải.** Đặt $f(0) = a$. Cho $x = y = 0$ vào $(1)$ được $f(f(0)) = a^2$. Cho $x = y = t$ vào $(1)$ được

$$(f(t))^2 = t^2 + a^2 \qquad (2)$$

Từ $(2)$ suy ra $f(x_1) = f(x_2) \Rightarrow x_1^2 = x_2^2$, và $(f(-t))^2 = (f(t))^2$, hay $(f(x) - f(-x))(f(x) + f(-x)) = 0 \quad (3)$.

Thay $y = 0$ vào $(1)$ có $f(f(x)) = af(x) + f(x) - a \quad (4)$. Thay $x = 0$ vào $(1)$ (rồi thay $-y$ bằng $x$) có $f(f(x)) = af(-x) + f(-x) - a \quad (5)$.

Từ $(4)$ và $(5)$ suy ra $a(f(x) - f(-x)) + f(x) + f(-x) = 2a \quad (6)$.

Nếu tồn tại $x_0 \ne 0$ sao cho $f(-x_0) = f(x_0)$ thì $(6)$ cho $f(x_0) = a = f(0)$, kéo theo $x_0^2 = 0$, vô lí. Vậy $f(-x) = -f(x)$ với mọi $x \in \mathbb{R}$.

Thế vào $(6)$ được $a(1 - f(x)) = 0 \; \forall x \in \mathbb{R}$, suy ra $a = 0$ (vì $f$ không thể là hàm hằng $1$). Khi đó $(2)$ trở thành $(f(x) - x)(f(x) + x) = 0$.

Nếu tồn tại $x_0 \ne 0$ để $f(x_0) = -x_0$ thì từ $(4)$ với $a = 0$ ta có $f(f(x)) = f(x)$, suy ra $-x_0 = f(x_0) = f(f(x_0)) = f(-x_0) = -f(x_0) = x_0 \Rightarrow x_0 = 0$, vô lí.

Vậy $f(x) = x \; \forall x \in \mathbb{R}$. Thử lại thỏa mãn. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Bài dựa theo đề thi HSG Quốc gia năm 2005 (Bài 4, Bảng A). Lưu ý tránh ngộ nhận $(f(-t))^2 = (f(t))^2 \; \forall t \Rightarrow$ hàm chẵn hoặc hàm lẻ trên toàn $\mathbb{R}$.

### Bài T12/403

*Với mỗi $n \in \mathbb{N}^*$, kí hiệu $a_n$ là số các song ánh $f: \{1, 2, \dots, n\} \to \{1, 2, \dots, n\}$ thỏa mãn $f(f(k)) = k \; (*)$ với mọi $k$.*
*1) Chứng minh $a_n$ chẵn với mọi $n \ge 2$.*
*2) Chứng minh với $n \ge 10$ và $n \;\vdots\; 3$ thì $a_n - a_{n-9}$ chia hết cho $3$.*

**Lời giải.** *(Theo bạn Bùi Quang Tiến, 10A, THPT Nhị Chiểu, Kinh Môn, Hải Dương).*

Dễ thấy $a_1 = 1$, $a_2 = 2$. Với $n \ge 3$, chia các song ánh thỏa $(*)$ thành hai loại:
- $f(n) = n$: thu hẹp lên $\{1, \dots, n - 1\}$ có $a_{n-1}$ song ánh.
- $f(n) = m \ne n$ (có $n - 1$ cách chọn $m$): khi đó $f(m) = n$, thu hẹp lên $\{1, \dots, n\} \setminus \{m, n\}$ có $a_{n-2}$ song ánh.

Ta có hệ thức truy hồi: $a_n = a_{n-1} + (n - 1)a_{n-2}$ ($n \ge 3$).

1) Từ $a_1 = 1, a_2 = 2 \Rightarrow a_3 = 4$, quy nạp dễ dàng suy ra $a_n \;\vdots\; 2$ với mọi $n \ge 2$.
2) Ta chứng minh kết quả mạnh hơn: $a_{n+3} \equiv a_n \pmod 3 \; \forall n \ge 1$, cụ thể $a_{3k+1} \equiv 1$, $a_{3k+2} \equiv 2$, $a_{3k+3} \equiv 1 \pmod 3$ với mọi $k \in \mathbb{N}$. Quy nạp theo $k$:
   - Với $k = 0$: $a_1 = 1, a_2 = 2, a_3 = 4 \equiv 1 \pmod 3$ (đúng).
   - Giả sử đúng với $k$, ta có:
     $a_{3k+4} = a_{3k+3} + (3k + 3)a_{3k+2} \equiv 1 \pmod 3$,
     $a_{3k+5} = a_{3k+4} + (3k + 4)a_{3k+3} \equiv 1 + 1 \cdot 1 \equiv 2 \pmod 3$,
     $a_{3k+6} = a_{3k+5} + (3k + 5)a_{3k+4} \equiv 2 + 2 \cdot 1 \equiv 1 \pmod 3$.

Từ đó $a_n \equiv a_{n-3} \equiv a_{n-6} \equiv a_{n-9} \pmod 3$, tức $a_n - a_{n-9} \;\vdots\; 3$. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Ngoài bạn Tiến, bạn Vũ Huy Hoàng (11A1, THPT Tây Thụy Anh, Thái Bình) cũng có lời giải tốt.

### Bài L1/403

*Một tàu điện chạy đều trên đường thẳng nằm ngang với vận tốc $v$, dòng điện qua động cơ là $I_1 = 100\,\text{A}$, hiệu suất $H_1 = 90\%$. Khi lên dốc với cùng vận tốc $v$, dòng điện là $I_2$; nếu tắt máy cho xuống chính dốc đó, tàu chuyển động thẳng đều. Tính $I_2$ (hao phí điện năng chỉ do tỏa nhiệt trên cuộn dây động cơ).*

**Lời giải.**
- Trên đường ngang: $F_c v = H_1 U I_1 \quad (1)$.
- Khi lên dốc: $(F_c + mg\sin\alpha)v = H_2 U I_2 \quad (2)$.
- Khi tắt máy xuống dốc đều: $F_c = mg\sin\alpha \quad (3)$.

Từ $(2)$ và $(3)$ suy ra $2F_c v = H_2 U I_2 \quad (4)$.

Do hao phí trên điện trở $R$ của cuộn dây là $0{,}1 U I_1 = I_1^2 R \Rightarrow R = \dfrac{0{,}1 U}{I_1} \quad (5)$. Phương trình $(4)$ viết lại thành $2F_c v = U I_2 - I_2^2 R \quad (6)$.

Từ $(1), (5), (6)$ rút ra phương trình: $0{,}1 I_2^2 - I_1 I_2 + 2H_1 I_1^2 = 0$. Thay $I_1 = 100\,\text{A}$ và $H_1 = 0{,}9$, giải được $I_2 \approx 765\,\text{A}$ hoặc $I_2 \approx 235\,\text{A}$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Quang):* Các bạn có lời giải tốt: Vũ Toàn Thắng (Hải Dương), Đinh Việt Thắng (Nam Định).

### Bài L2/403

*Hai lò xo nhẹ $L_1, L_2$ cùng độ cứng $k = 20\,\text{N/m}$, chiều dài tự nhiên $l_0 = 40\,\text{cm}$. Hai vật nhỏ (I) và (II) cùng khối lượng $m = 100\,\text{g}$ bố trí thẳng đứng như hình vẽ: đầu trên $L_1$ cố định tại $A$, đầu dưới $L_2$ gắn với vật (II) đặt trên sàn ngang tại $B$, $AB = L$, $g = 10\,\text{m/s}^2$. Lúc đầu hệ cân bằng, truyền cho vật (I) vận tốc $v_0 = 40\,\text{cm/s}$ theo phương thẳng đứng. Tìm điều kiện của $L$ để vật (II) vẫn đứng yên và cả hai lò xo luôn giãn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/407/figures/11-l2-403.svg' | relative_url }}" alt="Hình vẽ Bài L2/403 — Hệ hai lò xo và hai vật">
</figure>

**Lời giải.** Nếu vật (II) đứng yên thì vật (I) dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{2k}{m}} = 20\,\text{rad/s}$ và biên độ $A = \dfrac{v_0}{\omega} = 2\,\text{cm}$.

Tại vị trí cân bằng của vật (I), gọi $\Delta l_1, \Delta l_2$ là độ giãn của $L_1, L_2$. Ta có

$$k\Delta l_1 = mg + k\Delta l_2 \quad (1), \qquad \Delta l_1 + \Delta l_2 = L - 2l_0 \quad (2)$$

Suy ra $\Delta l_2 = \dfrac{L}{2} - l_0 - \dfrac{mg}{2k} \quad (3)$.

- Điều kiện hai lò xo luôn giãn (chỉ cần $L_2$ luôn giãn ngay cả khi vật I ở vị trí thấp nhất):

$$\Delta l_2 - A \ge 0 \implies L \ge 2l_0 + \frac{mg}{k} + 2A = 2 \cdot 0{,}4 + \frac{0{,}1 \cdot 10}{20} + 2 \cdot 0{,}02 = 0{,}89\,\text{m} = 89\,\text{cm}.$$

- Điều kiện vật (II) không bị nhấc khỏi sàn (tại vị trí cao nhất của vật I):

$$k(\Delta l_2 + A) \le mg \implies L \le 2l_0 + \frac{3mg}{k} - 2A = 2 \cdot 0{,}4 + \frac{3 \cdot 0{,}1 \cdot 10}{20} - 2 \cdot 0{,}02 = 0{,}91\,\text{m} = 91\,\text{cm}.$$

Vậy điều kiện của $L$ là $89\,\text{cm} \le L \le 91\,\text{cm}$. $\blacksquare$

*Nhận xét (Nguyễn Văn Thuận):* Các bạn có lời giải tốt đến từ Bắc Ninh, Nam Định, Hải Dương, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh.
