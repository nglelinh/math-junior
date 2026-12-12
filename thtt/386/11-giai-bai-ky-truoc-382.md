---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 382 và Cuộc thi Kỉ niệm 45 năm THTT)"
slug: "11-giai-bai-ky-truoc-382"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 386
month: "08"
year: 2009
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/386/11-giai-bai-ky-truoc-382/
---

## Các bài của số 382

### ★ Bài T1/382

*Hãy so sánh tổng gồm $2010$ số hạng $\dfrac{1}{2009} + \dfrac{2}{2009^2} + \dfrac{3}{2009^3} + \dots + \dfrac{2009}{2009^{2009}} + \dfrac{2010}{2009^{2010}}$ với $\dfrac{2009}{2008^2}$.*

**Lời giải.** Ta giải bài toán tổng quát hơn: So sánh tổng ($n > 1$)

$$S = \frac{1}{n} + \frac{2}{n^2} + \frac{3}{n^3} + \dots + \frac{n}{n^n} + \frac{n+1}{n^{n+1}} \quad \text{với } \frac{n}{(n - 1)^2}.$$

Biến đổi $\dfrac{S}{n} = \dfrac{1}{n^2} + \dfrac{2}{n^3} + \dots + \dfrac{n}{n^{n+1}} + \dfrac{n+1}{n^{n+2}}$. Lấy hiệu $S - \dfrac{S}{n}$ ta được

$$\frac{n - 1}{n}S = \frac{1}{n} + \frac{1}{n^2} + \frac{1}{n^3} + \dots + \frac{1}{n^{n+1}} - \frac{n+1}{n^{n+2}}. \qquad (1)$$

Đặt $T = \dfrac{1}{n} + \dfrac{1}{n^2} + \dfrac{1}{n^3} + \dots + \dfrac{1}{n^{n+1}}$ thì từ $(1)$ có $\dfrac{n - 1}{n}S < T$ $(2)$.

Ta có $\dfrac{n - 1}{n}T = T - \dfrac{T}{n} = \dfrac{1}{n} - \dfrac{1}{n^{n+2}} < \dfrac{1}{n}$, hay $(n - 1)T < 1$ $(3)$. Từ $(2)$ và $(3)$ có $\dfrac{(n - 1)^2}{n}S < 1$ hay $S < \dfrac{n}{(n - 1)^2}$.

Cho $n = 2009$ ta thu được $\dfrac{1}{2009} + \dfrac{2}{2009^2} + \dots + \dfrac{2010}{2009^{2010}} < \dfrac{2009}{2008^2}$. $\square$

**Nhận xét.** Bạn Phạm Văn Quyền (Nghệ An) có cách tách sai phân trực tiếp từng số hạng; bạn Hoàng Văn Nam (Thanh Hóa) tổng quát cho mọi $a \ge 2, n \ge 1$. Nhiều bạn đọc ở Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh có lời giải tốt. *(Việt Hải)*

---

### ★ Bài T2/382

*Tìm một nghiệm của đa thức $P(x) = x^3 + ax^2 + bx + c$. Biết rằng đa thức có nghiệm và $a + 2b + 4c = -\dfrac{1}{2}$.*

**Lời giải.** Ta có giả thiết $a + 2b + 4c = -\dfrac{1}{2}$ tương đương với $\dfrac{1}{2} + a + 2b + 4c = 0$. Chia cả hai vế cho $4$ ta được

$$\frac{1}{8} + \frac{a}{4} + \frac{b}{2} + c = 0 \Leftrightarrow \left(\frac{1}{2}\right)^3 + a\left(\frac{1}{2}\right)^2 + b\left(\frac{1}{2}\right) + c = 0 \Leftrightarrow P\left(\frac{1}{2}\right) = 0.$$

Vậy $x = \dfrac{1}{2}$ là một nghiệm của đa thức. $\square$

**Nhận xét.** Cũng có thể thay $a = -2b - 4c - \frac{1}{2}$ để phân tích $P(x) = \left(x - \frac{1}{2}\right)\bigl(x^2 - 2bx - 2c(1 + 2x)\bigr)$. Nhiều bạn ở Vĩnh Phúc, Bắc Giang, Bắc Ninh, Ninh Bình, Nghệ An, Hà Tĩnh, Quảng Ngãi có lời giải tốt. *(Nguyễn Anh Dũng)*

---

### ★ Bài T3/382

*Xét các số thực không âm thay đổi $a_1, a_2, \dots, a_9$ có tổng bằng $1$. Đặt $S_k = a_k + a_{k+1} + a_{k+2} + a_{k+3}$ ($k = 1, 2, \dots, 6$). Gọi $M = \max\{S_1, S_2, S_3, S_4, S_5, S_6\}$. Hãy xác định giá trị nhỏ nhất của $M$.*

**Lời giải.**

**Cách 1.** Ta có $12M \ge 4S_1 + S_2 + S_3 + S_4 + S_5 + 4S_6 = 4\sum_{i=1}^9 a_i + a_2 + 2a_3 + 3a_4 + 3a_6 + 2a_7 + a_8 \ge 4 \Rightarrow M \ge \dfrac{1}{3}$.

$M = \dfrac{1}{3}$ khi và chỉ khi $\begin{cases} a_2 = a_3 = a_4 = a_6 = a_7 = a_8 = 0 \\ a_1 = a_5 = a_9 = \dfrac{1}{3}. \end{cases}$ $(*)$

**Cách 2.** Nhận thấy $S_1 + S_2 + S_6 = \sum_{i=1}^9 a_i + a_2 + a_3 + a_4 \ge 1$ nên $\max\{S_1, S_2, S_6\} \ge \dfrac{1}{3}$. Tương tự $\max\{S_1, S_3, S_6\} \ge \dfrac{1}{3}$, $\max\{S_1, S_4, S_6\} \ge \dfrac{1}{3}$, $\max\{S_1, S_5, S_6\} \ge \dfrac{1}{3}$. Suy ra $M \ge \dfrac{1}{3}$, đẳng thức xảy ra khi thỏa mãn $(*)$. $\square$

**Nhận xét.** Ba bạn có lời giải tốt: Nguyễn Thế Bảo (Vĩnh Phúc), Nguyễn Khắc Tùng (Thanh Hóa), Võ Trần Tâm (Quảng Trị). *(Phạm Thị Bạch Ngọc)*

---

### ★ Bài T4/382

*Cho $m, n, a, b, c$ là các số thực thỏa mãn các đẳng thức $m^{1000} + n^{1000} = a$; $m^{2000} + n^{2000} = \dfrac{2b}{3}$; $m^{5000} + n^{5000} = \dfrac{c}{36}$. Tìm hệ thức giữa $a, b, c$ không phụ thuộc vào $m, n$.*

**Lời giải.** Đặt $m^{1000} = x$, $n^{1000} = y \Rightarrow \begin{cases} x + y = a \\ x^2 + y^2 = \dfrac{2b}{3} \\ x^5 + y^5 = \dfrac{c}{36}. \end{cases}$

Ta có:
- $xy = \dfrac{(x + y)^2 - (x^2 + y^2)}{2} = \dfrac{3a^2 - 2b}{6}$.
- $x^3 + y^3 = (x + y)^3 - 3xy(x + y) = \dfrac{2ab - a^3}{2}$.
- $x^5 + y^5 = (x^2 + y^2)(x^3 + y^3) - x^2 y^2 (x + y)$, suy ra

$$\frac{c}{36} = \frac{2b}{3}\cdot\frac{2ab - a^3}{2} - \frac{(3a^2 - 2b)^2}{36}\cdot a = \frac{20ab^2 - 9a^5}{36} \Leftrightarrow 9a^5 - 20ab^2 + c = 0.$$

Đây là hệ thức liên hệ giữa $a, b, c$ không phụ thuộc vào $m, n$. $\square$

**Nhận xét.** Tất cả các bạn đều tìm đúng kết quả. Nhiều bạn ở Vĩnh Phúc, Hải Dương, Thanh Hóa, Nghệ An, Bình Định, Quảng Ngãi, Quảng Trị, Khánh Hòa có lời giải tốt. *(Trần Hữu Nam)*

---

### ★ Bài T5/382

*Cho tam giác $ABC$ vuông tại $A$ với đường cao $AH$. Trên nửa mặt phẳng bờ $BC$ có chứa điểm $A$ lấy điểm $D$ sao cho $DB = DC = \dfrac{AB}{\sqrt{2}}$. Chứng minh rằng $BD, DH$ và $HA$ là độ dài ba cạnh của một tam giác vuông.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-t5-382.svg' | relative_url }}" alt="Hình vẽ Bài T5/382 — Tam giác vuông ABC và điểm D cân trên BC">
  <figcaption>Hình vẽ Bài T5/382</figcaption>
</figure>

**Lời giải.** Gọi $K$ là trung điểm của $BC$, ta có $DK \perp BC$ (do $DB = DC$). Do đó

$$DB^2 - DH^2 = (DK^2 + BK^2) - (DK^2 + HK^2) = BK^2 - HK^2 = AK^2 - HK^2 = AH^2.$$

Suy ra $DB^2 = DH^2 + AH^2$. Vậy $BD, DH$ và $HA$ là độ dài ba cạnh của một tam giác vuông. $\square$

**Nhận xét.** Trong giả thiết chỉ cần $DB = DC$ (không cần điều kiện bằng $\frac{AB}{\sqrt{2}}$). Rất nhiều bạn đọc trên cả nước có lời giải tốt. *(Nguyễn Xuân Bình)*

---

### ★ Bài T6/382

*Tìm giá trị lớn nhất của $x^2 + y^2$ trong đó $x, y$ là hai số nguyên thuộc $[-2009;\, 2009]$ và thỏa mãn điều kiện $(x^2 - 2xy - y^2)^2 = 4$.*

**Lời giải.** Nhận thấy nếu $(x;\, y)$ là một nghiệm thì $(-x;\, -y), (-y;\, x), (y;\, -x)$ cũng là nghiệm, hơn nữa $x = 0$ hay $y = 0$ đều không là nghiệm, vì vậy ta chỉ cần xét $1 \le x, y \le 2009$.

**Cách 1.** Xét điều kiện $(x^2 - 2xy - y^2)^2 = 4$ $(1)$.
- Nếu $x = 1$, từ $(1)$ suy ra $y = 1$.
- Nếu $x > 1$, ta chứng minh $x > 2y$. Thật vậy, nếu $x < 2y$ thì $x - 2y \le -1 \Rightarrow x(x - 2y) < -1 \Rightarrow x^2 - 2xy - y^2 < -2 \Rightarrow (x^2 - 2xy - y^2)^2 > 4$ (vô lí); nếu $x = 2y$ thì $y^4 = 4$ (vô lí). Do đó $x > 2y$.

Mặt khác, nếu $(x;\, y)$ là nghiệm của $(1)$ thì $(x_1;\, y_1) = (y;\, x - 2y)$ cũng là nghiệm của $(1)$. Tiếp tục quá trình lùi vô hạn, cặp nghiệm nhỏ nhất là $(1;\, 1)$, từ đó truy ngược lên ta thu được các cặp nghiệm thỏa mãn $(1)$ với $1 \le x, y \le 2009$:

$$(1;1),\; (3;1),\; (7;3),\; (17;7),\; (41;17),\; (99;41),\; (239;99),\; (577;239),\; (1393;577).$$

Vậy giá trị lớn nhất của $x^2 + y^2$ là $1393^2 + 577^2$.

**Cách 2.** Đưa về phương trình Pell $t^2 - 2y^2 = \pm 2$ với $t = x - y > 0$ và giải bằng dãy truy hồi $t_{n+1} = 3t_n + 4y_n$, $y_{n+1} = 2t_n + 3y_n$, cũng thu được giá trị lớn nhất $1393^2 + 577^2$. $\square$

**Nhận xét.** Các bạn có lời giải tốt: Nguyễn Tuấn Dũng (Hải Dương), Mai Anh Bằng, Trần Thế Khải (Hà Nội), Mai Chí Đạt (Thanh Hóa), Phan Thành Chí (Quảng Ngãi), Huỳnh Công Bằng (Bến Tre). *(Nguyễn Thanh Hồng)*

---

### ★ Bài T7/382

*Cho đa thức với hệ số thực $P(x) = x^n + a_{n-1}x^{n-1} + \dots + a_1 x + a_0$ và $Q(x) = x^2 + x + 2009$. Biết rằng đa thức $P(x)$ có $n$ nghiệm thực phân biệt và đa thức $P(Q(x))$ không có nghiệm thực. Chứng minh rằng $P(2009) > \dfrac{1}{4^n}$.*

**Lời giải.** *(Theo bạn Hồ Diên Tuấn Anh, 11A1 Toán, THPT chuyên Lý Tự Trọng, TP. Cần Thơ)*

Do $P(x)$ có $n$ nghiệm thực phân biệt $x_1, x_2, \dots, x_n$ nên $P(x) = (x - x_1)(x - x_2)\cdots(x - x_n)$.

Do $P(Q(x))$ vô nghiệm nên $Q(x) \neq x_i$, $\forall x \in \mathbb{R}$ ($i = 1, 2, \dots, n$) $\Leftrightarrow x^2 + x + 2009 - x_i \neq 0$, $\forall x \in \mathbb{R}$ $\Leftrightarrow \Delta < 0 \Leftrightarrow \dfrac{1}{4} < 2009 - x_i$ ($i = 1, 2, \dots, n$).

Vậy $P(2009) = (2009 - x_1)\cdots(2009 - x_n) > \dfrac{1}{4^n}$. $\square$

**Nhận xét.** Nhiều bạn ở Bắc Ninh, Quảng Ninh, Thái Bình, Nghệ An, Đăk Lăk, Phú Yên có lời giải đúng và gọn. *(Đặng Hùng Thắng)*

---

### ★ Bài T8/382

*Cho lục giác đều $ABCDEF$. Gọi $G$ là trung điểm của $BF$. Lấy điểm $I$ trên cạnh $BC$ sao cho $BI = BG$, điểm $H$ trên đoạn $IG$ sao cho $\widehat{CDH} = 45^\circ$, điểm $K$ trên cạnh $EF$ sao cho $\widehat{DKE} = 45^\circ$. Chứng minh rằng tam giác $DHK$ là tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-t8-382.svg' | relative_url }}" alt="Hình vẽ Bài T8/382 — Lục giác đều ABCDEF và tam giác đều DHK">
  <figcaption>Hình vẽ Bài T8/382</figcaption>
</figure>

**Lời giải.**

**Cách 1.** Từ giả thiết $ABCDEF$ là lục giác đều, suy ra $\widehat{BDG} = 30^\circ$, $\widehat{CDG} = 60^\circ$, $DG \perp BF$, $\widehat{GBC} = 90^\circ$. Từ đó $\widehat{HDG} = \widehat{CDG} - \widehat{CDH} = 60^\circ - 45^\circ = 15^\circ = \dfrac{1}{2}\widehat{BDG}$.

Vậy $DH$ là phân giác của góc $\widehat{BDG}$. Kết hợp với $GH$ là phân giác của góc $\widehat{BGD}$ (do $\triangle BGI$ vuông cân nên $\widehat{DGH} = \widehat{HGB}$), suy ra $BH$ là phân giác của góc $\widehat{DBF}$, do đó $B, H, O$ thẳng hàng ($O$ là tâm của lục giác đều).

Hai tam giác $DHO$ và $DKE$ có $DO = DE$, $\widehat{HDO} = \widehat{KDE} = 15^\circ$, $\widehat{HOD} = \widehat{KED} = 120^\circ$ nên chúng bằng nhau (g.c.g), suy ra $HD = KD$. Lại có $\widehat{HDK} = \widehat{HDO} + \widehat{ODK} = \widehat{ODK} + \widehat{KDE} = \widehat{ODE} = 60^\circ$. Vậy tam giác $HDK$ đều.

**Cách 2.** Vì $\widehat{FDC} = \widehat{FBC} = 90^\circ$ nên $\widehat{FDH} = \widehat{BGH} = 45^\circ$, do đó tứ giác $GHDF$ nội tiếp, suy ra $\widehat{FHD} = \widehat{FGD} = 90^\circ$ nên tam giác $HFD$ vuông cân $\Rightarrow H, O, E$ cùng thuộc trung trực của đoạn $FD \Rightarrow \widehat{EHD} = \dfrac{1}{2}\widehat{FHD} = 45^\circ = \widehat{EKD} \Rightarrow$ tứ giác $EKHD$ nội tiếp $\Rightarrow \widehat{HDK} = \widehat{HEK} = 60^\circ$, $\widehat{HKD} = \widehat{HED} = 60^\circ \Rightarrow \triangle HKD$ đều. $\square$

**Nhận xét.** Rất nhiều bạn đọc trên cả nước tham gia giải với nhiều cách giải hay. *(Phan Thị Minh Nguyệt)*

---

### ★ Bài L1/382

*Một đoạn mạch xoay chiều $ABC$ chứa hai linh kiện: tụ điện $C$ và cuộn cảm có độ tự cảm $L$, điện trở thuần $r$ (như hình vẽ). Cho dòng điện xoay chiều tần số $f = 1000\text{ Hz}$ đi qua thì đo được $U_{AB} = 2\text{ V}$, $U_{BC} = \sqrt{3}\text{ V}$, $U_{AC} = 1\text{ V}$ và $I = 1\text{ mA}$. Cho biết nếu giữ cho $U_{AC}$ luôn bằng $1\text{ V}$, tăng tần số dòng điện lên quá $1000\text{ Hz}$ thì thấy dòng điện trong mạch giảm. Hỏi:*
1. *Đoạn mạch $AB$ chứa linh kiện gì? Đoạn mạch $BC$ chứa linh kiện gì?*
2. *Tính $L$ và $C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-l1-382.svg' | relative_url }}" alt="Hình vẽ Bài L1/382 — Đoạn mạch xoay chiều ABC">
  <figcaption>Hình vẽ Bài L1/382</figcaption>
</figure>

**Lời giải.**

1) Khi tăng tần số vượt quá $1000\text{ Hz}$ thì dòng điện trong mạch giảm nên tại tần số $f = 1000\text{ Hz}$ có hiện tượng cộng hưởng ($Z_L = Z_C$). Gọi $U_C$ và $U_d$ là hiệu điện thế hai đầu tụ điện và cuộn cảm, ta có $I = \dfrac{U_C}{Z_C} = \dfrac{U_d}{\sqrt{Z_L^2 + r^2}}$. Vì $Z_L = Z_C$ nên $U_d > U_C$. Theo bài cho $U_{AB} > U_{BC}$ nên đoạn mạch $AB$ chứa cuộn cảm ($L, r$), đoạn mạch $BC$ chứa tụ điện ($C$).

2) Ta có $Z_C = \dfrac{U_{BC}}{I} = 1000\sqrt{3} = \dfrac{1}{2\pi \cdot 1000 C}$, suy ra $C = \dfrac{1}{2\pi\sqrt{3}}\,\mu\text{F}$.

Từ điều kiện cộng hưởng ta tính được $L = \dfrac{\sqrt{3}}{2\pi}\text{ H}$. $\square$

*(Nguyễn Xuân Quang)*

---

### ★ Bài L2/382

*Một hệ thống các bản lề nối các đỉnh của ba hình thoi có tỉ lệ độ dài các cạnh là $3 : 2 : 1$ (như hình vẽ). Cho đỉnh $A_3$ chuyển động với vận tốc $v$ theo phương ngang. Tìm vận tốc của các đỉnh $A_1, A_2, B_1$ và $B_2$ tại thời điểm các cạnh của hình thoi vuông góc với nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-l2-382.svg' | relative_url }}" alt="Hình vẽ Bài L2/382 — Hệ thống ba hình thoi tỉ lệ cạnh 3:2:1">
  <figcaption>Hình vẽ Bài L2/382</figcaption>
</figure>

**Lời giải.** Đặt $l_3 = a$, $l_2 = 2a$, $l_1 = 3a$. Tại thời điểm $OB_1$ hợp với $Ox$ một góc $\alpha$, tọa độ các đỉnh là:
- $x_{B_1} = 3a\cos\alpha$, $y_{B_1} = 3a\sin\alpha$; $x_{A_1} = 6a\cos\alpha$, $y_{A_1} = 0$;
- $x_{B_2} = 8a\cos\alpha$, $y_{B_2} = 2a\sin\alpha$; $x_{A_2} = 10a\cos\alpha$, $y_{A_2} = 0$;
- $x_{A_3} = 12a\cos\alpha$, $y_{A_3} = 0$.

Theo giả thiết $v_{A_3} = \dfrac{dx_{A_3}}{dt} = -12a\sin\alpha\dfrac{d\alpha}{dt} = v \Rightarrow \sin\alpha\dfrac{d\alpha}{dt} = -\dfrac{v}{12a}$ $(3)$.

Từ $(3)$ tính được:
- $v_{A_1} = -6a\sin\alpha\dfrac{d\alpha}{dt} = \dfrac{v}{2}$; $v_{A_2} = -10a\sin\alpha\dfrac{d\alpha}{dt} = \dfrac{5v}{6}$.
- Với $B_1$: $v_{B_1 x} = \dfrac{v}{4}$, và tại $\alpha = 45^\circ$ (các cạnh vuông góc): $v_{B_1 y} = 3a\cos\alpha\dfrac{d\alpha}{dt} = -\dfrac{v}{4\tan\alpha} = -\dfrac{v}{4}$, nên $v_{B_1} = \dfrac{v}{2\sqrt{2}}$.
- Với $B_2$: $v_{B_2 x} = \dfrac{2v}{3}$, $v_{B_2 y} = -\dfrac{v}{6\tan\alpha} = -\dfrac{v}{6}$, nên $v_{B_2} = \dfrac{v\sqrt{17}}{6}$. $\square$

*(Nguyễn Văn Thuận)*

---

## Cuộc thi giải toán Kỉ niệm 45 năm Tạp chí Toán học & Tuổi trẻ

### ★ Bài T3/THCS

*Giải phương trình $\sqrt{\dfrac{x^3}{3 - 4x}} - \dfrac{1}{2\sqrt{x}} = \sqrt{x}$ $(1)$.*

**Lời giải.** Điều kiện xác định: $0 < x < \dfrac{3}{4}$. Khi đó

$$(1) \Leftrightarrow \sqrt{\frac{x^3}{3 - 4x}} = \sqrt{x} + \frac{1}{2\sqrt{x}} \Leftrightarrow \frac{x^3}{3 - 4x} = \frac{(2x + 1)^2}{4x} \Leftrightarrow 4x^4 - (3 - 4x)(2x + 1)^2 = 0 \qquad (2)$$

$$\Leftrightarrow 4x^4 + 16x^3 + 4x^2 - 8x - 3 = 0 \Leftrightarrow (2x^2 - 1)(2x^2 + 8x + 3) = 0 \Leftrightarrow x = \frac{\sqrt{2}}{2} \quad \left(\text{do } 0 < x < \frac{3}{4}\right).$$

Vậy phương trình $(1)$ có nghiệm duy nhất $x = \dfrac{\sqrt{2}}{2}$. $\square$ *(Nguyễn Minh Đức)*

---

### ★ Bài T4/THCS

*Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại $M, N$. Giả sử $AB$ là tiếp tuyến chung của $(O_1)$ và $(O_2)$ gần điểm $M$ với $A \in (O_1)$, $B \in (O_2)$. Lấy điểm $C$ nằm trên $(O_1)$ và nằm trong $(O_2)$, điểm $D$ nằm trên $(O_2)$ và nằm trong $(O_1)$. $AC$ và $BD$ cắt nhau tại $K$. Chứng minh rằng nếu $CD \parallel AB$ thì $\widehat{KMC} = \widehat{KMD}$.*

**Lời giải.**

**Cách 1.** *(Theo bạn Lê Quang Trọng, 8C, THCS Vĩnh Tường, Vĩnh Phúc)*

Giả sử đường tròn ngoại tiếp tam giác $MAB$ theo thứ tự cắt $AC, BD$ tại $E, F$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-t4-thcs-h1.svg' | relative_url }}" alt="Hình 1 Bài T4/THCS — Cách 1 với đường tròn ngoại tiếp MAB">
  <figcaption>Hình 1 (Bài T4/THCS)</figcaption>
</figure>

Vì $BA$ tiếp xúc với $(O_2)$ và tứ giác $ABME$ nội tiếp nên $\widehat{KDM} = \widehat{MBA} = \widehat{KEM}$, do đó tứ giác $DKME$ nội tiếp. Tương tự vì $AB$ tiếp xúc với $(O_1)$ và tứ giác $BAMF$ nội tiếp nên $\widehat{KCM} = \widehat{MAB} = \widehat{KFM}$, do đó tứ giác $CKMF$ nội tiếp.

Vì tứ giác $ABFE$ nội tiếp và $AB \parallel CD$ nên $\widehat{ECD} = \widehat{EAB} = \widehat{EFD}$, do đó tứ giác $CDEF$ nội tiếp. Suy ra $\widehat{KMD} = \widehat{KED} = \widehat{KFD} = \widehat{KMC}$.

**Cách 2.** *(Theo bạn Nguyễn Văn Thắng, 9B, THCS Lý Nhật Quang, Đô Lương, Nghệ An)*

Gọi $P, Q$ theo thứ tự là giao điểm của $CM, DM$ với $AB$; còn $E, F$ theo thứ tự là giao điểm của $KM$ với $AB, CD$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-t4-thcs-h2.svg' | relative_url }}" alt="Hình 2 Bài T4/THCS — Cách 2 với các giao điểm P, Q, E, F">
  <figcaption>Hình 2 (Bài T4/THCS)</figcaption>
</figure>

Vì $PA, QB$ theo thứ tự tiếp xúc với $(O_1), (O_2)$ nên $PA^2 = PM \cdot PC$ và $QB^2 = QM \cdot QD$. Chú ý $PQ \parallel CD$ ta có $\left(\dfrac{PA}{QB}\right)^2 = \dfrac{PM}{QM}\cdot\dfrac{PC}{QD} = \left(\dfrac{MC}{MD}\right)^2 \Rightarrow \dfrac{PA}{QB} = \dfrac{MC}{MD}$ $(1)$.

Mặt khác, vì $AB \parallel CD$, theo định lí Thales ta có $\dfrac{EA}{EB} = \dfrac{FC}{FD} = \dfrac{EP}{EQ} \Rightarrow \dfrac{FC}{FD} = \dfrac{EA - EP}{EB - EQ} = \dfrac{PA}{QB}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $\dfrac{MC}{MD} = \dfrac{FC}{FD} \Rightarrow \widehat{KMC} = \widehat{KMD}$. $\square$ *(Nguyễn Minh Hà)*

---

### ★ Bài T3/THPT

*Cho tam giác $ABC$ có $BC = a$, $AC = b$, $AB = c$. Gọi $G$ là trọng tâm tam giác đó; $G_1, G_2, G_3$ theo thứ tự là hình chiếu vuông góc của $G$ lên $BC, CA, AB$; $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$. Chứng minh hệ thức*

$$\frac{S_{G_1G_2G_3}}{S_{ABC}} = \frac{a^2 + b^2 + c^2}{36R^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/11-t3-thpt.svg' | relative_url }}" alt="Hình vẽ Bài T3/THPT — Tam giác bàn đạp G1G2G3 của trọng tâm G">
  <figcaption>Hình vẽ Bài T3/THPT</figcaption>
</figure>

**Lời giải.** Giả sử $h_a, h_b, h_c$ là độ dài các đường cao và $S$ là diện tích tam giác $ABC$. Vì $G$ là trọng tâm nên $GG_1 = \dfrac{h_a}{3}$, $GG_2 = \dfrac{h_b}{3}$, $GG_3 = \dfrac{h_c}{3}$.

Vì tứ giác $AG_3GG_2$ nội tiếp nên $\widehat{G_3GG_2} + \widehat{G_3AG_2} = 180^\circ \Rightarrow \sin\widehat{G_3GG_2} = \sin A$. Do đó theo định lí sin:

$$S_{GG_3G_2} = \frac{1}{2}GG_2 \cdot GG_3 \sin\widehat{G_3GG_2} = \frac{1}{2}\left(\frac{2S}{3b}\right)\left(\frac{2S}{3c}\right)\left(\frac{a}{2R}\right) = \frac{S \cdot a^2}{36R^2}. \qquad (1)$$

Hoàn toàn tương tự $S_{GG_3G_1} = \dfrac{S \cdot b^2}{36R^2}$ $(2)$ và $S_{GG_1G_2} = \dfrac{S \cdot c^2}{36R^2}$ $(3)$. Cộng $(1), (2), (3)$ suy ra $\dfrac{S_{G_1G_2G_3}}{S_{ABC}} = \dfrac{a^2 + b^2 + c^2}{36R^2}$. $\square$

**Nhận xét.** Hai bạn Vũ Minh Thắng (Hà Nội) và Nguyễn Việt Khánh (Cần Thơ) còn khái quát hóa cho điểm $M$ bất kì trong tam giác với tỉ số $\frac{S_{M_1M_2M_3}}{S_{ABC}} = \frac{k_2k_3a^2 + k_3k_1b^2 + k_1k_2c^2}{4R^2}$. *(Hồ Quang Vinh)*

---

### ★ Bài T4/THPT

*Tìm tất cả các hàm số $f: \mathbb{R}_+ \to \mathbb{R}_+$ thỏa mãn điều kiện*

$$f(xy)f(yz)f(zx)f(x+y)f(y+z)f(z+x) = 2009 \qquad (1)$$

*với mọi $x, y, z$ dương.*

**Lời giải.** *(Theo bạn Bùi Đăng Khoa, lớp 10A1, THPT chuyên Lê Quý Đôn, Bình Định)*

Cho $x = y = z = t$, từ $(1)$ thu được $f(2t)f(t^2) = \sqrt[3]{2009}$ $(2)$.

Tiếp theo cho $x = y = t, z = 1$ ta được $f(t^2)f(2t)\bigl(f(t)f(t+1)\bigr)^2 = 2009$. Kết hợp với $(2)$ suy ra $f(t)f(t+1) = \sqrt[3]{2009}$ $(3)$.

Thay $t$ bởi $t + 1$ trong $(3)$ rồi kết hợp với $(3)$ suy ra $f(t + 2) = f(t)$, $\forall t \in \mathbb{R}_+$ $(4)$.

Trong $(1)$ chọn $z = 1$ và kết hợp với $(3)$ thu được $f(xy)f(x + y) = \sqrt[3]{2009}$ $(5)$. Lần lượt thay $y = 2$ và $y = 4$ trong $(5)$ rồi kết hợp với $(4)$ suy ra $f(2x) = f(4x)$, hay $f(2t) = f(t)$, $\forall t \in \mathbb{R}_+$ $(7)$.

Từ $(4), (5), (7)$ cho ta $(f(x))^2 = \sqrt[3]{2009}$, hay $f(x) = \sqrt[6]{2009}$ (do $f(x) > 0$). Thử lại thấy thỏa mãn.

Lập luận tương tự cho bài toán tổng quát: $\prod_{1 \le i < j \le n} f(x_i x_j) f(x_i + x_j) = a$ có nghiệm duy nhất là hàm hằng $f(x) \equiv a^{\frac{1}{n(n-1)}}$. $\square$ *(Nguyễn Văn Mậu)*
