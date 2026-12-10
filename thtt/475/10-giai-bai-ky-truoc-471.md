---
layout: thtt_article
title: "Giải bài kỳ trước (Bài T1/471 – T12/471, L1/471 – L2/471)"
slug: "10-giai-bai-ky-truoc-471"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 475
month: 1
year: 2017
magazine_pages: "18–26"
lang: vi
permalink: /thtt/475/10-giai-bai-ky-truoc-471/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/471
*Cho các số nguyên $a, b, c$ thỏa mãn $abc = 2015^{2016}$. Tìm số dư của phép chia tổng $19a^2 + 5b^2 + 1890c^2$ cho $24$.*

**Lời giải.** Vì $2015^{2016}$ là số lẻ không chia hết cho $3$ nên $a, b, c$ đều lẻ và không chia hết cho $3$. Với mọi số nguyên lẻ không chia hết cho $3$, ta có $a^2 - 1 \vdots 8$ và $a^2 - 1 \vdots 3$, suy ra $a^2 - 1, b^2 - 1, c^2 - 1$ đều chia hết cho $24$.

Viết lại:
$$19a^2 + 5b^2 + 1890c^2 = 19(a^2 - 1) + 5(b^2 - 1) + 1890(c^2 - 1) + 1914.$$
Vậy số dư cần tìm bằng số dư của $1914$ chia cho $24$, tức là $18$. $\square$

*VIỆT HẢI*

## Bài T2/471
*Chứng minh rằng nếu $a^2 + ab + b^2$ chia hết cho $10$ thì $a^3 - b^3$ chia hết cho $1000$ ($a, b \in \mathbb{Z}$).*

**Lời giải.** Từ $(a^2 + ab + b^2) \vdots 10$ suy ra $a^3 - b^3 = (a - b)(a^2 + ab + b^2) \vdots 10$, nên $a^3$ và $b^3$ có cùng chữ số tận cùng. Vì phép lập phương là song ánh trên tập chữ số tận cùng $\{0, 1, \dots, 9\}$, suy ra $a$ và $b$ có cùng chữ số tận cùng, kéo theo $a^2, ab, b^2$ có cùng chữ số tận cùng. Do $a^2 + ab + b^2$ tận cùng là $0$ nên chữ số tận cùng của $a^2, ab, b^2$ là $0$, suy ra $a \vdots 10$ và $b \vdots 10$. Do đó $(a^3 - b^3) \vdots 1000$. $\square$

*NGUYỄN XUÂN BÌNH*

## Bài T3/471
*Giải phương trình $\sqrt{2x - 2} + \sqrt[3]{x - 2} = \dfrac{9 - x}{\sqrt[3]{8x - 16}}$.*

**Lời giải.** Điều kiện: $x \ge 1, x \ne 2$. Đặt $a = \sqrt{2x - 2} \ge 0$, $b = \sqrt[3]{x - 2} \ne 0$, ta có $a^2 = 2b^3 + 2$. Phương trình trở thành:
$$a + b = \frac{16 - a^2}{4b} \Leftrightarrow (a + 2b)^2 = 16 \Leftrightarrow a = 4 - 2b \;\text{ hoặc }\; a = -4 - 2b.$$
Nếu $a = -4 - 2b$ thì $b \le -2$, mâu thuẫn với $2b^3 = a^2 - 2 \ge -2 \Rightarrow b \ge -1$. Với $a = 4 - 2b$, thay vào $a^2 = 2b^3 + 2$ được $(b - 1)(b^2 - b + 7) = 0 \Leftrightarrow b = 1 \Rightarrow x = 3$. Vậy nghiệm duy nhất là $x = 3$. $\square$

*PHẠM THỊ BẠCH NGỌC*

## Bài T4/471
*Cho $\triangle ABC$. Bên ngoài tam giác vẽ các tam giác đều $ABD$ và $ACE$. Gọi $O$ là tâm tam giác đều $ACE$. Trên tia đối tia $OE$ lấy $F$ sao cho $OF = OE$. Chứng minh $DF = BO$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/giai-t4-471.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T4/471">
</figure>

**Lời giải.** Vì $OE = OF = OA$ và $\widehat{AOF} = 60^\circ$ nên $\triangle AOF$ đều $\Rightarrow AO = AF$. Lại có $\widehat{DAB} = \widehat{FAO} = 60^\circ$ nên $\widehat{DAF} = \widehat{BAO}$. Do đó $\triangle DAF = \triangle BAO$ (c.g.c), suy ra $DF = BO$. $\square$

*NGUYỄN THANH HỒNG*

## Bài T5/471
*Cho $f(x) = 20x^2 - 11x + 2016$. Chứng minh tồn tại số nguyên $\alpha$ sao cho $f(\alpha) \vdots 2^{20^{11^{1960}}}$.*

**Lời giải.** Quy nạp theo $n$ rằng tồn tại $\alpha_n \in \mathbb{Z}$ sao cho $f(\alpha_n) \vdots 2^n$. Với $n = 1$, chọn $\alpha_1 = 2$ ($f(2) \vdots 2$). Giả sử $\beta = f(\alpha_k) \vdots 2^k$. Chọn $\alpha_{k+1} = \alpha_k + \beta$, ta có:
$$f(\alpha_{k+1}) = f(\alpha_k) + \beta(20\beta + 40\alpha_k - 11) = 10\beta(2\beta + 4\alpha_k - 1) \vdots 2^{k+1}.$$
(Cách khác của *Nguyễn Đặng Nhật Minh*: chứng minh với mọi $n$ chẵn, $f(1), \dots, f(n)$ lập thành hệ thặng dư đầy đủ modulo $n$.) $\square$

*TRẦN HỮU NAM*

## Bài T6/471
*Giải phương trình $\dfrac{\log_2 x}{x^4 - 10x^2 + 26} = \dfrac{5 - x^2}{\log_2^2 x + 1}$.*

**Lời giải.** Điều kiện $x > 0$. Phương trình tương đương:
$$\log_2^3 x + \log_2 x = (5 - x^2)^3 + (5 - x^2).$$
Vì $f(t) = t^3 + t$ đồng biến trên $\mathbb{R}$ nên $\log_2 x = 5 - x^2 \Leftrightarrow x^2 + \log_2 x - 5 = 0$. Hàm $g(x) = x^2 + \log_2 x - 5$ đồng biến trên $(0; +\infty)$ và $g(2) = 0$, nên nghiệm duy nhất là $x = 2$. $\square$

*NGUYỄN ANH DŨNG*

## Bài T7/471
*Cho $x, y > 0$ thỏa mãn $(\sqrt{x} + 1)(2\sqrt{y} + 4) + y \ge 13$. Tìm GTNN của $P = \dfrac{x^4}{y} + \dfrac{y^3}{x} + y$.*

**Lời giải.** Theo AM–GM:
$$13 \le 2\sqrt{xy} + 2\sqrt{y} + 4\sqrt{x} + 4 + y \le (x + y) + (y + 1) + 2(x + 1) + 4 + y \Rightarrow x + y \ge 2.$$
Lại có:
$$P = \left(\frac{x^4}{y} + y\right) + \left(\frac{y^3}{x} + x + 1\right) - x - 1 \ge 2x^2 + 3y - x - 1 = 2(x^2 + 1) + 3y - x - 3 \ge 3(x + y) - 3 \ge 3.$$
Vậy $\min P = 3$ khi $x = y = 1$. $\square$

*NGUYỄN MINH ĐỨC*

## Bài T8/471
*Cho tam giác nhọn $ABC$. Chứng minh $\sqrt[3]{\cot A + \cot B} \ge \dfrac{16}{3}\cot A \cot B \cot C$.*

**Lời giải.** Đặt $x = \cot A, y = \cot B > 0$, ta có $\cot C = \dfrac{1 - xy}{x + y} > 0$. Cần chứng minh $3^3(x + y)^4 \ge 16^3 x^3 y^3 (1 - xy)^3$. Áp dụng AM–GM:
$$3^3(x + y)^4 \ge 3^3 \cdot 16x^2 y^2 = \frac{1}{3} \cdot 16x^2 y^2 [3xy + (1 - xy) + (1 - xy) + (1 - xy)]^4 \ge 16^3 x^3 y^3 (1 - xy)^3.$$
Đẳng thức xảy ra khi $\cot A = \cot B = \dfrac{1}{2}$, $\cot C = \dfrac{3}{4}$. $\square$

*HỒ QUANG VINH*

## Bài T9/471
*Cho $a, b, c > 0$ thỏa mãn $a + b + c = abc$. Chứng minh:*
$$\sqrt{(1 + a^2)(1 + b^2)} + \sqrt{(1 + b^2)(1 + c^2)} + \sqrt{(1 + c^2)(1 + a^2)} - \sqrt{(1 + a^2)(1 + b^2)(1 + c^2)} \ge 4.$$

**Lời giải.** Ta có $(1 + a^2)(1 + b^2)(1 + c^2) = (ab + bc + ca - 1)^2 + (a + b + c - abc)^2 = (ab + bc + ca - 1)^2$, và $ab + bc + ca \ge 9 > 1$, nên $\sqrt{(1 + a^2)(1 + b^2)(1 + c^2)} = ab + bc + ca - 1$. Mặt khác $\sqrt{(1 + a^2)(1 + b^2)} = \sqrt{(ab + 1)^2 + (a - b)^2} \ge ab + 1$. Cộng ba bất đẳng thức tương tự thu được đpcm. Đẳng thức khi $a = b = c = \sqrt{3}$. $\square$

*ĐẶNG HÙNG THẮNG*

## Bài T10/471
*Một trung tâm mở $7$ lớp học hè, mỗi lớp $40$ học sinh, mỗi học sinh học ít nhất $1$ lớp và hai lớp bất kỳ có không quá $9$ học sinh chung. Chứng minh có ít nhất $120$ học sinh.*

**Lời giải.** Gọi $n$ là số học sinh và $a_j$ là số lớp học sinh thứ $j$ học. Ta có $\sum_{j=1}^n a_j = 7 \cdot 40 = 280$. Đếm số cặp $(\times, \times)$ theo cột:
$$S = \sum_{j=1}^n C_{a_j}^2 = \frac{1}{2}\sum_{j=1}^n a_j^2 - 140 \ge \frac{280^2}{2n} - 140.$$
Đếm theo từng cặp $2$ lớp: $S \le 9 C_7^2 = 189$. Suy ra $\dfrac{280^2}{2n} - 140 \le 189 \Rightarrow n \ge \dfrac{280^2}{2 \cdot 329} > 119 \Rightarrow n \ge 120$. $\square$

*VŨ ĐÌNH HÒA*

## Bài T11/471 (in nhầm T11/470)
*Tìm tất cả các hàm liên tục $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(xy) = f\left(\dfrac{x^2 + y^2}{2}\right) + (x - y)^2$, $\forall x, y \in \mathbb{R}$.*

**Lời giải.** Đặt $f(0) = c$. Thay $y = 0$ được $f(t) = -2t + c$ với mọi $t \ge 0$. Thay $y = 1$ vào phương trình:
$$f(x) = f\left(\frac{x^2 + 1}{2}\right) + (x - 1)^2 = -2 \cdot \frac{x^2 + 1}{2} + c + (x - 1)^2 = c - 2x, \quad \forall x \in \mathbb{R}.$$
Thử lại thỏa mãn (không cần dùng giả thiết liên tục). $\square$

*NGUYỄN VĂN MẬU*

## Bài T12/471
*Cho $\triangle ABC$ nội tiếp, tâm nội tiếp $I$. Đường thẳng $\Delta$ qua $I$ vuông góc $AI$; $E, F \in \Delta$ sao cho $\widehat{EBA} = \widehat{FCA} = 90^\circ$. $M, N \in BC$ sao cho $ME \parallel NF \parallel AI$. Chứng minh $(ABC)$ và $(AMN)$ tiếp xúc nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/giai-t12-471.svg' | relative_url }}" alt="Hình minh họa lời giải Bài T12/471">
</figure>

**Lời giải.** Dùng bổ đề: với $M, N \in BC$, $(ABC)$ và $(AMN)$ tiếp xúc nhau khi và chỉ khi $\widehat{MAB} = \widehat{NAC}$. Gọi $I_b, I_c$ là các tâm bàng tiếp đối diện $B, C$ và $S = BC \cap I_b I_c$. Ta có $AIEI_c$ là hình chữ nhật nên $\widehat{MI_c S} = 90^\circ$; tương tự $\widehat{NI_b S} = 90^\circ$. Vì $(AS I_b I_c) = -1$ và $I_c M \parallel I_b N$ nên $\dfrac{MI_c}{NI_b} = \dfrac{SI_c}{SI_b} = \dfrac{AI_c}{AI_b}$, suy ra $\triangle AMI_c \backsim \triangle ANI_b \Rightarrow \widehat{MAI_c} = \widehat{NAI_b} \Rightarrow \widehat{MAB} = \widehat{NAC}$ (đpcm). $\square$

*NGUYỄN MINH HÀ*

## Bài L1/471 & L2/471 (Vật lí)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/figures/giai-l1-471.svg' | relative_url }}" alt="Hình minh họa Bài L1/471">
</figure>

- **Bài L1/471:** Lực ma sát nghỉ cực đại $F_{\text{ms}} = \mu(P + T\cos\alpha) = 200 + 0{,}32T$; cân bằng mômen quanh $A$: $F_{\max} = n F_{\text{ms}}$; cân bằng ngang: $F_{\max} = F_{\text{ms}} + T\sin\alpha$.
  - a) Với $n = 2$: $F_{\max} = 856\text{ N}$, $F_{\text{ms}} = 428\text{ N}$, $T = 714\text{ N}$.
  - b) $F_{\max} = \dfrac{120n}{0{,}92 - 0{,}32n} \to \infty$ khi $n = 2{,}875 \Rightarrow BC = 0{,}65\text{ m}$.
  - c) Với $n = 2{,}5, F = 900\text{ N}$: $T = 1000\text{ N}$. (*Nguyễn Xuân Quang*)
- **Bài L2/471:** Khối lượng tương đối $m = \dfrac{m_0}{\sqrt{1 - v^2/c^2}}$; năng lượng phôtôn $E = hf = mc^2 \Rightarrow m = \dfrac{hf}{c^2} \ne 0$, trong khi khối lượng nghỉ $m_0 = 0$. Do đó phải có $v = c$. (*Đinh Thị Thái Quỳnh*)
