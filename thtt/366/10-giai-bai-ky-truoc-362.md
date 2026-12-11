---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 362)"
slug: "10-giai-bai-ky-truoc-362"
section: "Giải bài kì trước"
author: "Hoàng Trọng Hảo, Nguyễn Việt Hải, Nguyễn Anh Dũng, Phạm Thị Bạch Ngọc, Trần Hữu Nam, Hồ Quang Vinh, Nguyễn Xuân Bình, Đặng Hùng Thắng, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Minh Hà, Nguyễn Đăng Phất, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 366
month: "12"
year: 2007
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/366/10-giai-bai-ky-truoc-362/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/photos/banner-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/362

*Cho $S = \dfrac{1}{2^2} + \dfrac{2}{2^3} + \cdots + \dfrac{n}{2^{n+1}} + \cdots + \dfrac{2006}{2^{2007}}$. So sánh $S$ với $1$.*

**Lời giải.** Ta có $\dfrac{n}{2^{n+1}} = \dfrac{n + 1}{2^n} - \dfrac{n + 2}{2^{n+1}}$ (*). Áp dụng (*) với $n = 1, 2, \dots, 2006$ ta được

$$S = \left(\frac{2}{2} - \frac{3}{2^2}\right) + \left(\frac{3}{2^2} - \frac{4}{2^3}\right) + \cdots + \left(\frac{2007}{2^{2006}} - \frac{2008}{2^{2007}}\right) = 1 - \frac{2008}{2^{2007}}.$$

Nên $S < 1$. $\square$

*Nhận xét.* Bài toán tổng quát tính $A = \dfrac{1}{a^2} + \dfrac{2}{a^3} + \cdots + \dfrac{n}{a^{n+1}}$ (với $a \ne 1$ và $n \in \mathbb{N}^*$) được giải vắn tắt như sau:

$$Aa - A = \frac{1}{a} + \frac{1}{a^2} + \cdots + \frac{1}{a^n} - \frac{n}{a^{n+1}} = B - \frac{n}{a^{n+1}}; \qquad Ba - B = 1 - \frac{1}{a^n} \Rightarrow B = \frac{1}{a - 1} - \frac{1}{(a - 1)a^n}.$$

Tính được $A = \dfrac{1}{(a - 1)^2} - \dfrac{a + n(a - 1)}{(a - 1)^2 a^{n+1}}$. Với $n = 2006, a = 2$ thì $A = S = 1 - \dfrac{2008}{2^{2007}}$.

*(Tòa soạn biểu dương nhiều bạn lớp 5–6 tại Yên Bái, Bắc Ninh, Vĩnh Phúc, Hà Nội, Hải Dương, Hà Tĩnh, Nghệ An, Quảng Ngãi, Thanh Hóa có lời giải tốt. — Hoàng Trọng Hảo)*

## Bài T2/362

*Giả sử $AH$ là đường cao của tam giác $ABC$ vuông ở $A$. Gọi $P$ và $Q$ theo thứ tự là giao điểm các đường phân giác trong của các tam giác $ABH$ và $ACH$. Đường thẳng $PQ$ cắt $AB$ tại $E$ và cắt $AC$ tại $F$. Chứng minh rằng $AE = AF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-t2-362.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/362">
</figure>

**Lời giải.** Giả sử tia phân giác $BP$ cắt tia phân giác $CQ$ tại $K$ và cắt $AQ$ tại $M$, tia $CQ$ cắt $AP$ tại $N$ thì $AK$ là tia phân giác của góc $BAC$ (1).

Ta có $\widehat{BAH} = \widehat{ACH}$ (2). Từ đó $\widehat{BAP} = \widehat{ACN}$, suy ra $\widehat{CAN} + \widehat{ACN} = \widehat{CAN} + \widehat{BAP} = 90^\circ$, nên $CN \perp AP$. Chứng minh tương tự có $BM \perp AQ$. Tam giác $APQ$ có ba đường cao đồng quy nên $AK \perp PQ$ (3). Từ (1) và (3) suy ra tam giác $AEF$ cân tại $A$ hay $AE = AF$. $\square$

*Nhận xét.* Ngoài cách giải nêu trên (cách 1) xin nêu một số cách chứng minh khác:
- **Cách 2.** Tia $AQ$ cắt $BC$ tại $D$. Sử dụng (2) có $\widehat{ADB} = \widehat{ACD} + \widehat{CAD} = \widehat{BAH} + \widehat{HAD} = \widehat{BAD}$ nên $\triangle ABD$ cân tại $B$, mà $BP$ là tia phân giác của góc $BAD$ nên $BM \perp AD$. Tương tự có $CN \perp AP$, rồi lập luận như ở cách 1.
- **Cách 3.** Ta có $\widehat{PAQ} = \dfrac{1}{2}\widehat{BAH} + \dfrac{1}{2}\widehat{CAH} = 45^\circ$. Mặt khác $\widehat{AQN} = \widehat{CAQ} + \widehat{ACQ} = \dfrac{1}{2}\widehat{CAH} + \dfrac{1}{2}\widehat{ACH} = 45^\circ$, suy ra $\widehat{ANQ} = 90^\circ$ hay $CN \perp AP$. Tương tự có $BM \perp AQ$, rồi lập luận như ở cách 1.
- **Cách 4.** Trên $AB$ lấy $E'$ và trên $AC$ lấy $F'$ sao cho $AE' = AF' = AH$ thì $\widehat{AE'F'} = \widehat{AF'E'} = 45^\circ$. $E'F'$ cắt tia $AP$ ở $P'$ và cắt tia $AQ$ ở $Q'$. Dễ thấy $\triangle AP'E' = \triangle AP'H$ (c.g.c), suy ra $\widehat{AHP'} = 45^\circ$ và $\widehat{BHP'} = 45^\circ$ nên $P$ trùng $P'$. Tương tự $Q$ trùng $Q'$, suy ra $E$ trùng $E'$ và $F$ trùng $F'$.

*(Nhiều bạn học sinh THCS tại Phú Thọ, Vĩnh Phúc, Bắc Giang, Bắc Ninh, Hà Tây, Hưng Yên, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Quảng Ngãi, Khánh Hòa có lời giải đúng, trình bày gọn. — Nguyễn Việt Hải)*

## Bài T3/362

*Tìm tất cả các cặp số nguyên dương $(x; y)$ sao cho $4x^2 + 6x + 3$ chia hết cho $2xy - 1$.*

**Lời giải.** Lưu ý rằng $4x^2 + 6x + 3$ chia hết cho $2xy - 1$ khi và chỉ khi $m = \dfrac{4x^2 + 6x + 3}{2xy - 1}$ (1) là một số nguyên. Từ đó

$$my = \frac{4x^2 y + 6xy + 3y}{2xy - 1} = 2x + 3 + \frac{2x + 3y + 3}{2xy - 1} \in \mathbb{Z} \Rightarrow \frac{2x + 3y + 3}{2xy - 1} \in \mathbb{Z}.$$

Vì $x, y$ là các số nguyên dương và $2xy - 1$ là ước của $2x + 3y + 3$ nên

$$2xy - 1 \le 2x + 3y + 3 \Rightarrow 2x(y - 1) \le 3y + 4. \qquad (2)$$

Xét các trường hợp:

1) Nếu $y = 1$ thì từ (1) suy ra $m = \dfrac{4x^2 + 6x + 3}{2x - 1} = 2x + 4 + \dfrac{7}{2x - 1}$. $m$ là số nguyên nên $2x - 1$ là ước của $7$, do đó $2x - 1 = 1 \Leftrightarrow x = 1$ hoặc $2x - 1 = 7 \Leftrightarrow x = 4$. Các cặp số $(x; y) = (1; 1), (4; 1)$ thỏa mãn bài toán.

2) Nếu $y \ge 2$ thì từ (2) suy ra $x \le \dfrac{3y + 4}{2(y - 1)} = \dfrac{3}{2} + \dfrac{7}{2y - 2} \le \dfrac{3}{2} + \dfrac{7}{2} = 5$. Do đó $x \in \{1, 2, 3, 4, 5\}$. Từ (1) và $y \ge 2$, ta có các khả năng sau:
- Với $x = 1$: $m = \dfrac{13}{2y - 1} \in \mathbb{Z}$ và $2y - 1 \ge 3 \Rightarrow 2y - 1 = 13 \Rightarrow y = 7$; cặp $(1; 7)$ thỏa mãn.
- Với $x = 2$: $m = \dfrac{31}{4y - 1} \in \mathbb{Z}$ và $4y - 1 \ge 7 \Rightarrow 4y - 1 = 31 \Rightarrow y = 8$; cặp $(2; 8)$ thỏa mãn.
- Với $x = 3$: $m = \dfrac{57}{6y - 1} \in \mathbb{Z}$ và $6y - 1 \ge 11 \Rightarrow 6y - 1 = 57 \Rightarrow y \notin \mathbb{N}$.
- Với $x = 4$: $m = \dfrac{91}{8y - 1} \in \mathbb{Z}$ và $8y - 1 \ge 15 \Rightarrow 8y - 1 = 91 \Rightarrow y \notin \mathbb{N}$.
- Với $x = 5$: $m = \dfrac{133}{10y - 1} \in \mathbb{Z}$ và $10y - 1 \ge 19 \Rightarrow 10y - 1 = 19 \Rightarrow y = 2$ (hoặc $10y - 1 = 133 \Rightarrow y \notin \mathbb{N}$); cặp $(5; 2)$ thỏa mãn.

Vậy các cặp số nguyên dương phải tìm là $(x; y) = (1; 1), (4; 1), (1; 7), (2; 8), (5; 2)$. $\square$

*(Biểu dương các bạn tại Lạng Sơn, Hải Dương, Hà Tây, Hà Nội, Nghệ An, Phú Yên, Sóc Trăng, Cần Thơ có lời giải tốt. — Nguyễn Anh Dũng)*

## Bài T4/362

*Giải phương trình $\sqrt{2x^2 + 4x + 7} = x^4 + 4x^3 + 3x^2 - 2x - 7$.*

**Lời giải.**

**Cách 1.** Biến đổi PT như sau:

$$4\sqrt{2x^2 + 4x + 7} = (2x^2 + 4x + 7)^2 - 16(2x^2 + 4x + 7) + 35.$$

Đặt $\sqrt{2x^2 + 4x + 7} = a$ (với $a \ge \sqrt{5}$), ta có

$$4a = a^4 - 16a^2 + 35 \Leftrightarrow (a^2 - 6)^2 = (2a + 1)^2 \Leftrightarrow (a^2 - 2a - 7)(a^2 + 2a - 5) = 0. \qquad (*)$$

Với $a \ge \sqrt{5}$ thì $a^2 + 2a - 5 > 0$, nên từ (*) suy ra $a^2 - 2a - 7 = 0$. PT này có hai nghiệm là $1 \pm 2\sqrt{2}$. Đối chiếu với điều kiện $a \ge \sqrt{5}$ chỉ chọn được $a = 1 + 2\sqrt{2}$. Khi đó $\sqrt{2x^2 + 4x + 7} = 1 + 2\sqrt{2} \Leftrightarrow x^2 + 2x - (1 + 2\sqrt{2}) = 0$ (**). PT (**) có hai nghiệm là $-1 \pm \sqrt{2 + 2\sqrt{2}}$. Vậy tập nghiệm của PT đã cho là $\{-1 \pm \sqrt{2 + 2\sqrt{2}}\}$.

**Cách 2.** Biến đổi PT về dạng $\sqrt{2(x + 1)^2 + 5} = (x + 1)^4 - 3(x + 1)^2 - 5$. Đặt $(x + 1)^2 = u$; $\sqrt{2(x + 1)^2 + 5} = v$ (với $u \ge 0, v \ge \sqrt{5}$). Ta có hệ

$$\begin{cases} u^2 - 3u - 5 = v \\ 2u + 5 = v^2 \end{cases} \Leftrightarrow \begin{cases} u^2 - u = v^2 + v \\ 2u + 5 = v^2 \end{cases} \Leftrightarrow \begin{cases} u - v - 1 = 0 \\ v = \sqrt{2u + 5}. \end{cases}$$

Dẫn đến $u^2 - 4u - 4 = 0$, PT này có hai nghiệm $2 \pm 2\sqrt{2}$. Do $u \ge 0$ nên chọn $u = 2 + 2\sqrt{2}$. Từ đó suy ra kết quả như cách 1. $\square$

*(Nhiều bạn học sinh THCS trên cả nước có lời giải tốt theo hai cách trên. — Phạm Thị Bạch Ngọc)*

## Bài T5/362

*Tìm giá trị lớn nhất của biểu thức $A = \dfrac{x}{x^2 + yz} + \dfrac{y}{y^2 + zx} + \dfrac{z}{z^2 + xy}$, trong đó $x, y, z$ là các số thực dương thỏa mãn $x^2 + y^2 + z^2 = xyz$.*

**Lời giải.** Nhận xét rằng với mọi số $a, b, c$ ta luôn có $(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$ hay $a^2 + b^2 + c^2 \ge ab + bc + ca$ (1). Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Áp dụng BĐT Cauchy và BĐT (1), kết hợp với giả thiết $x^2 + y^2 + z^2 = xyz$, ta có

$$\begin{aligned}
A &\le \frac{x}{2\sqrt{x^2 \cdot yz}} + \frac{y}{2\sqrt{y^2 \cdot zx}} + \frac{z}{2\sqrt{z^2 \cdot xy}} = \frac{1}{2}\left(\frac{1}{\sqrt{y}} \cdot \frac{1}{\sqrt{z}} + \frac{1}{\sqrt{z}} \cdot \frac{1}{\sqrt{x}} + \frac{1}{\sqrt{x}} \cdot \frac{1}{\sqrt{y}}\right) \\
&\le \frac{1}{2}\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = \frac{1}{2} \cdot \frac{yz + xz + xy}{xyz} \le \frac{1}{2} \cdot \frac{x^2 + y^2 + z^2}{xyz} = \frac{1}{2}.
\end{aligned}$$

Rõ ràng $A = \dfrac{1}{2} \Leftrightarrow x = y = z = 3$. Vậy $\max A = \dfrac{1}{2} \Leftrightarrow x = y = z = 3$. $\square$

*(Biểu dương các bạn tại Vĩnh Phúc, Bắc Ninh, Hải Dương, Hà Nội, Nam Định, Hà Tây, Nghệ An, TP. Hồ Chí Minh, Phú Yên có lời giải ngắn gọn. — Trần Hữu Nam)*

## Bài T6/362

*Giả sử $O$ là một điểm bất kì nằm trong tam giác $ABC$. $AO$ cắt $BC$ tại $M$, $BO$ cắt $AC$ tại $N$, $CO$ cắt $AB$ tại $P$. Chứng minh rằng giá trị của biểu thức $\left(\dfrac{OA \cdot AP}{OP}\right)\left(\dfrac{OB \cdot BM}{OM}\right)\left(\dfrac{OC \cdot CN}{ON}\right)$ không phụ thuộc vào vị trí điểm $O$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-t6-362.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/362">
</figure>

**Lời giải.** *(Theo đa số các bạn).* Sử dụng phương pháp tỉ số diện tích. Ta thấy $\dfrac{S_{AOP}}{S_{BOP}} = \dfrac{AP}{BP}$, suy ra $\dfrac{S_{AOP}}{S_{AOP} + S_{BOP}} = \dfrac{AP}{AB}$ (1). Mặt khác $\dfrac{S_{AOP} + S_{BOP}}{S_{BOM}} = \dfrac{OA}{OM}$ (2). Từ (1) và (2) thu được

$$\frac{S_{AOP}}{S_{BOM}} = \frac{OA \cdot AP}{AB \cdot OM}. \qquad (3)$$

Tương tự cũng có $\dfrac{S_{BOM}}{S_{CON}} = \dfrac{OB \cdot BM}{BC \cdot ON}$ (4) và $\dfrac{S_{CON}}{S_{AOP}} = \dfrac{OC \cdot CN}{AC \cdot OP}$ (5). Nhân (3), (4) và (5) theo vế, ta được

$$\left(\frac{OA \cdot AP}{AB \cdot OM}\right)\left(\frac{OB \cdot BM}{BC \cdot ON}\right)\left(\frac{OC \cdot CN}{AC \cdot OP}\right) = 1.$$

Vậy $\left(\dfrac{OA \cdot AP}{OP}\right)\left(\dfrac{OB \cdot BM}{OM}\right)\left(\dfrac{OC \cdot CN}{ON}\right) = AB \cdot BC \cdot CA$. Chứng tỏ giá trị của biểu thức đã cho ở đề bài không phụ thuộc vào vị trí điểm $O$. $\square$

*(Nhiều bạn tại Bắc Ninh, Vĩnh Phúc, Nam Định, Thái Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Cần Thơ có lời giải tốt. — Hồ Quang Vinh)*

## Bài T7/362

*Giả sử đường tròn $(O)$ với tâm $O$ bán kính $R$. Qua $M$ vẽ hai dây cung $CD$ và $EF$ không đi qua tâm $O$. Hai tiếp tuyến tại $C, D$ của $(O)$ cắt nhau tại $A$, hai tiếp tuyến tại $E, F$ của $(O)$ cắt nhau tại $B$. Chứng minh rằng hai đường thẳng $OM$ và $AB$ vuông góc với nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-t7-362.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/362">
</figure>

**Lời giải.**

**Cách 1.** Ta chứng minh cho trường hợp điểm $M$ nằm trong đường tròn $(O)$ và hai dây $CD, EF$ có vị trí như hình vẽ. Các trường hợp còn lại, bạn đọc tự vẽ hình và chứng minh tương tự.

Gọi $H$ là giao điểm của $OM$ và $AB$; $P$ là giao điểm của $OA$ và $CD$; $Q$ là giao điểm của $OB$ và $EF$. Ta có $OA \perp CD$, $OB \perp EF$. Trong $\triangle OAC$ vuông tại $C$ có $CP$ là đường cao nên $OP \cdot OA = OC^2 = R^2$ (1). Trong $\triangle OBF$ vuông tại $F$ có $FQ$ là đường cao nên $OQ \cdot OB = OF^2 = R^2$ (2).

Từ (1), (2) suy ra $OP \cdot OA = OQ \cdot OB \Rightarrow \dfrac{OP}{OQ} = \dfrac{OB}{OA}$; góc $\widehat{POQ}$ chung, do đó $\triangle OPQ \sim \triangle OBA$ (c.g.c). Suy ra $\widehat{OAB} = \widehat{Q_1}$ (3). Mặt khác, $\widehat{OPM} = \widehat{OQM} = 90^\circ$ nên tứ giác $OPMQ$ nội tiếp được đường tròn, suy ra $\widehat{Q_1} = \widehat{M_1}$ (4). Ta lại có $\widehat{M_1} + \widehat{PMH} = 180^\circ$ (kề bù) (5). Từ (3), (4), (5) suy ra $\widehat{OAB} + \widehat{PMH} = 180^\circ$. Do đó tứ giác $AHMP$ nội tiếp được đường tròn. Vì $\widehat{APM} = 90^\circ$ suy ra $\widehat{AHM} = 90^\circ$. Vậy $OM \perp AB$.

**Cách 2.** Hạ $AA'$ và $BB'$ vuông góc với $OM$. Ta có $\triangle OPM \sim \triangle OA'A$, suy ra $OM \cdot OA' = OP \cdot OA = OC^2 = R^2$. Tương tự $OM \cdot OB' = R^2$, suy ra $OA' = OB' \Rightarrow A' \equiv B'$. $\square$

*Nhận xét.* Ngoài hai cách trên có thể sử dụng kiến thức về phương tích của điểm đối với đường tròn: $A$ và $B$ có cùng phương tích đối với đường tròn $(O)$ và đường tròn đường kính $OM$, suy ra đường thẳng $AB$ là trục đẳng phương của hai đường tròn, do đó $AB \perp OM$. *(Nguyễn Xuân Bình)*

## Bài T8/362

*Cho $p$ là một số nguyên tố lớn hơn $2007$ và $n$ là số nguyên dương lớn hơn $2006p$. Chứng minh rằng $C_n^{2006p} - C_k^{2006}$ chia hết cho $p$, trong đó $k = \left[\dfrac{n}{p}\right]$ là phần nguyên của $\dfrac{n}{p}$.*

**Lời giải.** *(Theo bạn Đoàn Nhật Minh, 11A14, THPT Ngô Gia Tự, Đăk Lăk).* Giả sử $n = kp + r$ ($0 \le r < p, k \ge 2006$). Xét dãy $n, n - 1, \dots, n - 2006p + 1$. Dãy này gồm $2006p$ số tự nhiên liên tiếp nên có đúng $2006$ số chia hết cho $p$. Các số đó là $kp, (k - 1)p, \dots, (k - 2005)p$.

Loại $2006$ số này ra và xét đồng dư theo modulo $p$ ta có dãy $1, 2, \dots, p - 1, 1, 2, \dots, p - 1$ (theo thứ tự nào đó) trong đó các số $1, 2, \dots, p - 1$ được lặp lại $2006$ lần. Như vậy

$$Q = \frac{n(n - 1)\cdots(n - 2006p + 1)}{kp(k - 1)p\cdots(k - 2005)p} \equiv [(p - 1)!]^{2006} \pmod p.$$

Theo định lí Wilson $(p - 1)! \equiv -1 \pmod p$ nên suy ra $Q \equiv 1 \pmod p$ (1). Ta có

$$C_n^{2006p} = \frac{n(n - 1)\cdots(n - 2006p + 1)}{(2006p)!} = \frac{Q \cdot k(k - 1)\cdots(k - 2005)p^{2006}}{(2006p)!} = \frac{Q \cdot k(k - 1)\cdots(k - 2005)}{R \cdot (2006)!} = \frac{Q C_k^{2006}}{R},$$

ở đó $R = \dfrac{(2006p)!}{2006!\, p^{2006}}$. Lí luận như trên (xét dãy $2006p, \dots, 2, 1$) ta được $R \equiv 1 \pmod p$ (3). Từ đó có $R \cdot C_n^{2006p} = Q \cdot C_k^{2006}$ (4). Vì $R \equiv Q \equiv 1 \pmod p$ nên ta thu được $C_n^{2006p} \equiv C_k^{2006} \pmod p$. Đó là điều phải chứng minh. $\square$

*Nhận xét.* Rất hoan nghênh bạn *Lê Duy Dũng* (11A1, THPT chuyên Vĩnh Phúc) đã đề xuất và giải đúng bài toán tổng quát: *"Cho $p$ là một số nguyên tố và $a, b, x, y$ là các số tự nhiên với $a > b > 0, 0 \le y \le x < p$. Chứng minh rằng $C_{pa+x}^{pb+y} \equiv C_a^b C_x^y \pmod p$."* *(Đặng Hùng Thắng)*

## Bài T9/362

*Cho dãy số $(u_n)$ được xác định bởi $u_1$ và $u_{n+1} = \dfrac{k + u_n}{1 - u_n}$, trong đó $k > 0, n = 1, 2, \dots$ Biết rằng $u_{13} = u_1$. Hãy tìm các giá trị của $k$.*

**Lời giải.** Chú ý $u_{n+1} = \dfrac{k + u_n}{1 - u_n} \Rightarrow \dfrac{u_{n+1}}{\sqrt{k}} = \dfrac{\sqrt{k} + \dfrac{u_n}{\sqrt{k}}}{1 - \sqrt{k} \cdot \dfrac{u_n}{\sqrt{k}}}$ (1). Đặt $\sqrt{k} = \tan\alpha$, $\dfrac{u_1}{\sqrt{k}} = \tan\beta$, với $0 < \alpha < \dfrac{\pi}{2}$, $-\dfrac{\pi}{2} < \beta < \dfrac{\pi}{2}$.

Từ (1), chứng minh bằng quy nạp theo $n = 1, 2, 3, \dots$ ta có $\dfrac{u_n}{\sqrt{k}} = \tan((n - 1)\alpha + \beta)$ với mọi $n \in \mathbb{N}^*$. Do đó $u_{13} = u_1 \Leftrightarrow \tan(12\alpha + \beta) = \tan\beta \Leftrightarrow 12\alpha = l\pi$ ($l \in \mathbb{Z}$). Vì $0 < \alpha < \dfrac{\pi}{2} \Rightarrow l \in \{1, 2, 3, 4, 5\}$, tương ứng $\alpha \in \left\{\dfrac{\pi}{12}, \dfrac{\pi}{6}, \dfrac{\pi}{4}, \dfrac{\pi}{3}, \dfrac{5\pi}{12}\right\}$.

Nhận xét rằng $\tan^2\dfrac{\pi}{12} = \dfrac{1 - \cos\frac{\pi}{6}}{1 + \cos\frac{\pi}{6}} = \dfrac{2 - \sqrt{3}}{2 + \sqrt{3}} = (2 - \sqrt{3})^2 = 7 - 4\sqrt{3}$ và $\tan^2\dfrac{5\pi}{12} = \cot^2\dfrac{\pi}{12} = 7 + 4\sqrt{3}$. Vậy có năm số dương $k$ thỏa mãn $u_{13} = u_1$ là

$$k \in \left\{7 - 4\sqrt{3},\; \frac{1}{3},\; 1,\; 3,\; 7 + 4\sqrt{3}\right\}. \quad \square$$

*Nhận xét.* Ngoài phương pháp lượng giác, có thể tính $u_7$ theo $u_1$ và $u_{13}$, hoặc xét hàm phân thức $f(x) = \dfrac{ax + b}{cx + d}$ sao cho $f(u_{n+1}) = t \cdot f(u_n) \Rightarrow t^{12} = 1$. *(Nguyễn Minh Đức)*

## Bài T10/362

*Giả sử $a, b, c$ là độ dài các cạnh của một tam giác. Chứng minh rằng $\dfrac{a}{\sqrt{a^2 + 3bc}} + \dfrac{b}{\sqrt{b^2 + 3ca}} + \dfrac{c}{\sqrt{c^2 + 3ab}} \ge \dfrac{3}{2}$.*

**Lời giải.** Đặt $A = \dfrac{a}{\sqrt{a^2 + 3bc}} + \dfrac{b}{\sqrt{b^2 + 3ca}} + \dfrac{c}{\sqrt{c^2 + 3ab}}$. Sử dụng liên tiếp bất đẳng thức Bunyakovski, ta có

$$\left(\frac{a}{\sqrt{a^2 + 3bc}} + \frac{b}{\sqrt{b^2 + 3ca}} + \frac{c}{\sqrt{c^2 + 3ab}}\right)\left(a\sqrt{a^2 + 3bc} + b\sqrt{b^2 + 3ca} + c\sqrt{c^2 + 3ab}\right) \ge (a + b + c)^2,$$

hay $A^2 \ge \dfrac{(a + b + c)^4}{\left(a\sqrt{a^2 + 3bc} + b\sqrt{b^2 + 3ca} + c\sqrt{c^2 + 3ab}\right)^2}$ (1), và

$$\left(a\sqrt{a^2 + 3bc} + b\sqrt{b^2 + 3ca} + c\sqrt{c^2 + 3ab}\right)^2 = \left(\sqrt{a}\sqrt{a^3 + 3abc} + \sqrt{b}\sqrt{b^3 + 3abc} + \sqrt{c}\sqrt{c^3 + 3abc}\right)^2 \le (a + b + c)(a^3 + b^3 + c^3 + 9abc). \quad (2)$$

Từ (1) và (2) ta có $A^2 \ge \dfrac{(a + b + c)^3}{a^3 + b^3 + c^3 + 9abc}$. Tiếp theo, ta chứng minh

$$\frac{(a + b + c)^3}{a^3 + b^3 + c^3 + 9abc} \ge \frac{9}{4} \Leftrightarrow 4(a + b + c)^3 - 9(a^3 + b^3 + c^3 + 9abc) \ge 0. \qquad (3)$$

Gọi $G$ là trọng tâm tam giác $ABC$, ta có

$$0 \le (a\overrightarrow{GA} + b\overrightarrow{GB} + c\overrightarrow{GC})^2 = a^2 GA^2 + b^2 GB^2 + c^2 GC^2 + ab(GA^2 + GB^2 - c^2) + bc(GB^2 + GC^2 - a^2) + ca(GC^2 + GA^2 - b^2).$$

Suy ra $aGA^2 + bGB^2 + cGC^2 \ge abc$ (4). Áp dụng công thức đường trung tuyến $GA^2 = \dfrac{2b^2 + 2c^2 - a^2}{9}$ và các đẳng thức tương tự vào (4) ta thu được

$$2(a + b + c)(ab + bc + ca) \ge a^3 + b^3 + c^3 + 15abc.$$

Do đó

$$4(a + b + c)^3 = 4(a^3 + b^3 + c^3) + 12(a + b + c)(ab + bc + ca) - 12abc \ge 4(a^3 + b^3 + c^3) + 6(a^3 + b^3 + c^3) + 78abc \ge 9(a^3 + b^3 + c^3 + 9abc).$$

Vậy (3) được chứng minh. Đẳng thức xảy ra khi và chỉ khi $a = b = c$, tức là tam giác $ABC$ là đều. $\square$ *(Nguyễn Văn Mậu)*

## Bài T11/362

*Xét tứ giác $ABCD$ có điểm $P$ tùy ý nằm bên trong nó. Gọi $M, N, K, L$ theo thứ tự là hình chiếu vuông góc của $P$ trên $AB, BC, CD, DA$. Chứng minh rằng $\dfrac{AB}{PM} + \dfrac{BC}{PN} + \dfrac{CD}{PK} + \dfrac{DA}{PL} \ge \dfrac{2p^2}{S}$ ($p, S$ theo thứ tự là nửa chu vi và diện tích của $ABCD$).*

**Lời giải.** *(Theo bạn Nguyễn Đức Tâm, 11A2, THPT chuyên Lê Quý Đôn, Đà Nẵng).* Đặt $AB = a, BC = b, CD = c, DA = d$, $S_{ABCD} = S$, $S_{PAB} = S_1, S_{PBC} = S_2, S_{PCD} = S_3, S_{PDA} = S_4$. Ta có

$$T = \frac{AB}{PM} + \frac{BC}{PN} + \frac{CD}{PK} + \frac{DA}{PL} = \frac{a^2}{2S_1} + \frac{b^2}{2S_2} + \frac{c^2}{2S_3} + \frac{d^2}{2S_4} = \frac{1}{2S}(S_1 + S_2 + S_3 + S_4)\left(\frac{a^2}{S_1} + \frac{b^2}{S_2} + \frac{c^2}{S_3} + \frac{d^2}{S_4}\right) \ge \frac{(a + b + c + d)^2}{2S} = \frac{4p^2}{2S} = \frac{2p^2}{S}.$$

Đẳng thức xảy ra khi và chỉ khi $\dfrac{a}{S_1} = \dfrac{b}{S_2} = \dfrac{c}{S_3} = \dfrac{d}{S_4} \Leftrightarrow PM = PN = PK = PL \Leftrightarrow ABCD$ là tứ giác ngoại tiếp và $P$ là tâm đường tròn nội tiếp của nó.

Chú ý $2S = S_{ABC} + S_{BCD} + S_{CDA} + S_{DAB} \le \dfrac{1}{2}ab + \dfrac{1}{2}bc + \dfrac{1}{2}cd + \dfrac{1}{2}da = \dfrac{1}{2}(a + c)(b + d) \le \dfrac{1}{2} \cdot \dfrac{1}{4}(a + c + b + d)^2 = \dfrac{1}{2}p^2 \Rightarrow \dfrac{2p^2}{S} \ge 8$ (*). Đẳng thức ở (*) xảy ra khi và chỉ khi $ABCD$ là hình chữ nhật. Vậy $\dfrac{AB}{PM} + \dfrac{BC}{PN} + \dfrac{CD}{PK} + \dfrac{DA}{PL} \ge 8$. Đẳng thức xảy ra khi và chỉ khi $ABCD$ là hình vuông và $P$ là tâm của nó. $\square$

*Nhận xét.* Giả thiết "các góc $\widehat{PAB}, \dots$ là góc nhọn" trong đề T11/362 là thừa, và bài toán tìm vị trí $P$ để tổng $\dfrac{AB}{PM} + \dfrac{BC}{PN} + \dfrac{CD}{PK} + \dfrac{DA}{PL}$ nhỏ nhất cho tứ giác bất kì đến nay vẫn chưa có lời giải tổng quát, nên tòa soạn phát biểu lại bài toán như trên. *(Nguyễn Minh Hà)*

## Bài T12/362

*Cho lăng trụ tam giác $ABC.A'B'C'$. Lấy các điểm $M, N$ theo thứ tự trên các cạnh $AA', CB$ sao cho $\dfrac{AM}{AA'} = \dfrac{CN}{CB}$. Chứng minh rằng độ dài đoạn $MN$ không bé hơn khoảng cách từ đỉnh $A'$ đến đường thẳng $C'B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-t12-362.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/362">
</figure>

**Lời giải.** *(Theo bạn Dương Tú, 11T, THPT chuyên Lê Quý Đôn, Bình Định và nhiều bạn khác).* Trong mặt bên $BCC'B'$ của lăng trụ kẻ tia $NP \parallel CC'$ cắt $BC'$ ở điểm $P$. Từ $NP \parallel CC' \parallel AA'$ và $CC' = AA'$ ta được $\dfrac{BN}{BC} = \dfrac{NP}{CC'} = \dfrac{NP}{AA'}$ (1). Mặt khác, từ giả thiết $\dfrac{AM}{AA'} = \dfrac{CN}{CB}$ ta lại có $\dfrac{MA'}{AA'} = \dfrac{BN}{BC}$ (2).

Đối chiếu (1) và (2) ta suy ra $NP \parallel MA'$ và $NP = MA'$, do đó tứ giác $MNPA'$ là một hình bình hành. Từ đó ta được $MN \parallel A'P$ và $MN = A'P$, rồi suy ra đpcm: $MN$ không bé hơn khoảng cách từ $A'$ đến đường thẳng $C'B$. Dấu đẳng thức xảy ra khi và chỉ khi điểm $P \equiv P_0$ với $A'P_0 \perp BC'$, và do đó $N_0 \in BC$ sao cho $P_0 N_0 \parallel C'C$ và $M \equiv M_0 \in AA'$ được xác định là đỉnh thứ tư của hình bình hành $A'P_0 N_0 M_0$. $\square$

*Nhận xét.* Bạn *Lê Xuân Thăng* (10A1, THPT Triệu Sơn 3, Thanh Hóa) nhận xét thêm rằng khẳng định vẫn đúng khi $M, N$ nằm trên hai đường thẳng $AA'$ và $CB$ nếu thay độ dài thông thường bởi độ dài đại số. *(Nguyễn Đăng Phất)*

## Bài L1/362

*Cho mạch điện như Hình 1. Biết $R_2 = R_5 = R_7 = R_8 = R$, $R_1 = 3R$, $R_3 = 4R$, $R_4 = 6R$, $R_6 = 4R$. Điện trở các vôn kế: $R_{V_1} = R$, $R_{V_2} = 2R$. Hiệu điện thế $U_{AB} = U$ không đổi. Bỏ qua điện trở các dây nối. Gọi số chỉ các vôn kế $V_1, V_2$ lần lượt là $U_{V_1}, U_{V_2}$. Xác định tỉ số $\dfrac{U_{V_1}}{U_{V_2}}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-l1-362-h1.svg' | relative_url }}" alt="Hình 1 — Sơ đồ mạch điện Bài L1/362">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** *(Theo bạn Phạm Đức Linh, 11 Lí, THPT chuyên Hưng Yên).* Giả sử dòng điện từ $A \to M$ là $I_1$, từ $A \to N$ là $I_2$, từ $M \to P$ là $I_3$ và từ $M \to N$ là $I_4$. Do tính đối xứng của (tổng) điện trở nửa bên trái và nửa bên phải mạch điện nên dòng điện từ $Q \to B$ là $I_1$, từ $P \to B$ là $I_2$, từ $N \to Q$ là $I_3$ còn từ $P \to Q$ là $I_4$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-l1-362-h2.svg' | relative_url }}" alt="Hình 2 — Phân bố dòng điện đối xứng Bài L1/362">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $I_1 = I_3 + I_4$ (1); $I_3 = I_2 + I_4$ (2); $U_{AN} = (3R + R)I_1 + R I_4 = 6R I_2 \Rightarrow 4I_1 + I_4 = 6I_2$ (3). Từ (1), (2) và (3) ta tìm được $9I_1 = 13I_2 \Rightarrow \dfrac{I_1}{I_2} = \dfrac{13}{9}$. Do vậy

$$\frac{U_{V_1}}{U_{V_2}} = \frac{R \cdot I_1}{2R \cdot I_2} = \frac{13}{2 \cdot 9} = \frac{13}{18}. \quad \square$$

*(Nguyễn Xuân Quang)*

## Bài L2/362

*Một cốc thủy tinh (chiết suất $n_2 = 1{,}5$) có đáy dày $e_2 = 0{,}6\text{ cm}$ (coi như một bản hai mặt song song). Trong cốc có một lớp nước dày $e_3 = 2\text{ cm}$, chiết suất $n_3 = \dfrac{4}{3}$, trên nước là một lớp dầu trong suốt dày $e_4 = 2{,}8\text{ cm}$, chiết suất $n_4 = 1{,}4$. Đặt một điểm sáng $A$ ở dưới đáy cốc $M$ và cách $M$ một khoảng $AM = d_1 = 1{,}5\text{ cm}$. Nếu đặt mắt ở phía trên lớp dầu $Q$ và nhìn thẳng đứng vào cốc thì sẽ thấy ảnh $A'$ của $A$. Hỏi ảnh này cách mặt lớp dầu $Q$ bao nhiêu centimet?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/366/figures/giai-l2-362.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/362">
</figure>

**Lời giải.** Có thể coi cốc thủy tinh có đáy dày chứa nước, dầu là một hệ các bản mặt song song, ghép sát nhau. Qua mỗi bản mặt song song thì vật lại cho ảnh ở gần bản hơn vật. Sơ đồ tạo ảnh:

$$A \xrightarrow{\;e_2\;} A_1 \xrightarrow{\;e_3\;} A_2 \xrightarrow{\;e_4\;} A'.$$

Áp dụng công thức bản hai mặt song song, ta có:

$$\begin{aligned}
AA_1 &= e_2\left(1 - \frac{1}{n_2}\right) = 0{,}6\left(1 - \frac{1}{1{,}5}\right) = 0{,}2\text{ (cm)}; \\
A_1 A_2 &= e_3\left(1 - \frac{1}{n_3}\right) = 2\left(1 - \frac{3}{4}\right) = 0{,}5\text{ (cm)}; \\
A_2 A' &= e_4\left(1 - \frac{1}{n_4}\right) = 2{,}8\left(1 - \frac{1}{1{,}4}\right) = 0{,}8\text{ (cm)}.
\end{aligned}$$

Khoảng cách từ $A$ đến $A'$ là $AA' = AA_1 + A_1 A_2 + A_2 A' = 0{,}2 + 0{,}5 + 0{,}8 = 1{,}5\text{ (cm)}$. Như vậy ảnh $A'$ trùng với điểm $M$. Ảnh $A'$ cách mặt lớp dầu $Q$ là

$$A'Q = MQ = e_2 + e_3 + e_4 = 0{,}6 + 2 + 2{,}8 = 5{,}4\text{ (cm)}. \quad \square$$

*(Nguyễn Văn Thuận)*
