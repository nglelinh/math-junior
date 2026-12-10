---
layout: thtt_article
title: "Lời giải các bài toán thi Quốc tế lần thứ 20"
slug: "03-loi-giai-thi-quoc-te-20"
section: "Thi Toán Quốc tế"
author: "Trần Cao Sơn, Lê Thống Nhất, Vũ Kim Tuấn"
issue: 106
month: 1
year: 1979
magazine_pages: "7–10"
lang: vi
permalink: /thtt/106/03-loi-giai-thi-quoc-te-20/
---

Trong số báo 104 đã giới thiệu về kỳ thi toán Quốc tế lần thứ 20 và các bài toán ra trong kỳ thi. Xin giới thiệu tiếp với các bạn lời giải của các bài toán đó.

Lời giải bài 1 ở đây của bạn *Trần Cao Sơn* (lớp 10 chuyên toán Trường Đại học Sư phạm Vinh) khác chút ít với cách giải trong đội dự thi của ta. Lời giải bài 2 dùng phần thuận của bạn Sơn, còn phần đảo được chứng minh một cách gọn nhất. Lời giải bài 3 của bạn *Lê Thống Nhất* (ĐHSP Vinh) sử dụng công thức mà hai bạn *Nguyễn Thanh Tùng* và *Nguyễn Trung Hà* trong đội dự thi nêu ra. Bài 4 và bài 5 có nhiều cách giải, ở đây chỉ trình bày một cách (cách giải trong bài của hai bạn *Lê Thống Nhất* và *Trần Cao Sơn* gửi Tòa soạn). Lời giải bài 6 của bạn *Vũ Kim Tuấn* (học sinh dự thi).

## Bài 1

Điều kiện để $1978^n$ và $1978^m$ có 3 chữ số cuối cùng giống nhau tương đương với

$$1978^n - 1978^m \;\vdots\; 1000 \iff 1978^m (1978^{n-m} - 1) \;\vdots\; 1000$$

Điều này xảy ra khi và chỉ khi:

a. $1978^m \;\vdots\; 8$ (vì $1000 = 8 \cdot 125$ mà $1978^{n-m} - 1$ là số lẻ nên không chia hết cho $8$), và

b. $1978^{n-m} - 1 \;\vdots\; 125$.

Điều kiện a tương đương với

$$2^m \cdot 989^m \;\vdots\; 2^3 \iff m \ge 3.$$

Do $1978 \equiv 103 \pmod{125}$ nên điều kiện b tương đương với

$$103^{n-m} - 1 \;\vdots\; 125.$$

Để $103^{n-m} - 1 \;\vdots\; 125$ thì:

1) $103^{n-m} - 1 \;\vdots\; 5 \iff n - m \;\vdots\; 4$. Đặt $n - m = 4k$.

2) $103^{n-m} - 1 \;\vdots\; 25$, tức $103^{4k} - 1 \;\vdots\; 25$.

Do $103 \equiv 3 \pmod{25}$, nên điều trên tương đương với

$$3^{4k} - 1 \;\vdots\; 25 \iff 81^k - 1 \;\vdots\; 25 \iff 6^k - 1 \;\vdots\; 25 \quad (\text{vì } 81 \equiv 6 \pmod{25})$$

$$\iff (6 - 1)(6^{k-1} + 6^{k-2} + \dots + 1) \;\vdots\; 25$$

$$\iff (6^{k-1} + 6^{k-2} + \dots + 1) \;\vdots\; 5 \tag{*}$$

Vì bao giờ cũng có $6^t \equiv 1 \pmod{5}$, nên $6^{k-1} + 6^{k-2} + \dots + 1 \equiv k \pmod{5}$. Vì vậy $(*)$ tương đương với $k \;\vdots\; 5$. Đặt $k = 5t$, ta có $n - m = 20t$.

Vậy $103^{n-m} - 1 = 103^{20t} - 1$.

Ta có $103^2 = 10609 \equiv 109 \pmod{125} \equiv -16 \pmod{125}$.

Vậy

$$\begin{aligned}
103^{20t} - 1 \;\vdots\; 125 &\iff 16^{10t} - 1 \;\vdots\; 125 \\
&\iff (16^2)^{5t} - 1 \;\vdots\; 125 \iff 6^{5t} - 1 \;\vdots\; 125 \\
&\iff 7776^t - 1 \;\vdots\; 125 \iff 26^t - 1 \;\vdots\; 125 \\
&\iff 26^{t-1} + 26^{t-2} + \dots + 1 \;\vdots\; 5 \\
&\iff t \;\vdots\; 5. \text{ Vậy } n - m \;\vdots\; 100.
\end{aligned}$$

Từ các điều kiện $n - m \;\vdots\; 100$ và $m \ge 3$ ta suy ra với $n = 103$, $m = 3$ thì tổng $n + m$ có giá trị nhỏ nhất.

## Bài 2

**Phần thuận.** Giả sử hình cầu đã cho có tâm là $O$. Ta tính $OQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-imo20-bai2-thuan.svg' | relative_url }}" alt="Hình minh họa Bài 2 phần thuận: Hình hộp chữ nhật với P, A, B, C trên mặt cầu tâm O">
  <figcaption>Minh họa Bài 2 — Phần thuận</figcaption>
</figure>

Ta có

$$\overrightarrow{PQ} = \overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}$$

và vì $PA, PB, PC$ đôi một vuông góc nên

$$PQ^2 = PA^2 + PB^2 + PC^2.$$

Như vậy:

$$\begin{aligned}
OQ^2 &= OP^2 + PQ^2 + 2\overrightarrow{OP} \cdot \overrightarrow{PQ} \\
&= OP^2 + PA^2 + PB^2 + PC^2 + 2\overrightarrow{OP} \cdot (\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}) \\
&= (PA^2 + OP^2 + 2\overrightarrow{OP} \cdot \overrightarrow{PA}) + (PB^2 + OP^2 + 2\overrightarrow{OP} \cdot \overrightarrow{PB}) \\
&\quad + (PC^2 + OP^2 + 2\overrightarrow{OP} \cdot \overrightarrow{PC}) - 2OP^2 \\
&= OA^2 + OB^2 + OC^2 - 2OP^2 \\
&= 3R^2 - 2OP^2 \quad (\text{trong đó } R \text{ là bán kính hình cầu}).
\end{aligned}$$

Từ đó ta có:

$$OQ = \sqrt{3R^2 - 2OP^2}.$$

Vậy $Q$ nằm trên một mặt cầu có tâm là $O$ và bán kính bằng $\sqrt{3R^2 - 2OP^2}$.

**Phần đảo.** Lấy $Q$ là điểm bất kỳ trên mặt cầu tâm $O$ bán kính $\sqrt{3R^2 - 2OP^2}$, ta phải chứng minh tồn tại ba điểm $A, B, C$ trên mặt cầu cho trước sao cho góc tam diện $PABC$ có ba mặt vuông và $Q$ là đỉnh đối xứng (qua tâm) của $P$ trong hình hộp chữ nhật có cạnh là $PA, PB, PC$.

Dựng mặt phẳng qua $O, P, Q$ cắt mặt cầu cho trước theo đường tròn $(c)$. Trên đường tròn $(c)$ lấy điểm $A$ sao cho $\widehat{PAQ} = 90^\circ$. Nối $PA$. Qua $P$ dựng mặt phẳng $\alpha$ vuông góc với $AP$. Giả sử $PS$ là hình chiếu vuông góc của $AQ$ xuống $\alpha$. Trên mặt phẳng $\alpha$ dựng một góc bằng $90^\circ$ có đỉnh là $P$ và phân giác là $PS$, góc này có các cạnh cắt mặt cầu ở $B$ và $C$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-imo20-bai2-dao.svg' | relative_url }}" alt="Hình minh họa Bài 2 phần đảo: Mặt phẳng alpha và đường tròn (c)">
  <figcaption>Minh họa Bài 2 — Phần đảo</figcaption>
</figure>

Theo cách dựng ta có $P.ABC$ là góc tam diện ba mặt vuông.

Dễ thấy rằng $PB = PC$, do đó hình hộp có cạnh là $PA, PB, PC$ có đỉnh đối xứng với $P$ phải nằm trên mặt phẳng qua $PS$ và vuông góc với $\alpha$; đồng thời nó phải nằm trên mặt phẳng qua $A$ và vuông góc với $AP$. Vậy đỉnh đó phải nằm trên giao tuyến của hai mặt phẳng đó.

Mặt khác theo phần thuận thì đỉnh nói trên phải nằm trên mặt cầu tâm $O$ bán kính $\sqrt{3R^2 - 2OP^2}$. Mặt cầu này cắt giao tuyến nói trên tại duy nhất điểm $Q$. Vậy $Q$ chính là đỉnh đối xứng của $P$ trong hình hộp có các cạnh $PA, PB, PC$.

Rõ ràng từ điểm $P$ ta dựng một góc tam diện ba mặt vuông $P.ABC$ có $A, B, C$ trên mặt cầu thì không phải lúc nào cũng có hai trong ba đoạn $PA, PB, PC$ bằng nhau. Từ đó ta suy ra ứng với một điểm $Q$ trên mặt cầu tâm $O$ bán kính $\sqrt{3R^2 - 2OP^2}$ có thể có nhiều hơn một bộ ba điểm $A, B, C$ trên mặt cầu cho trước thỏa mãn các điều kiện mà phần đảo phải chứng minh, song ta chỉ cần chỉ ra một bộ ba điểm $A, B, C$ như trên là đủ.

## Bài 3

Ta chứng minh bổ đề: *Với mọi số tự nhiên $n \ge 1$ thì $g(n) = f(n) + n$.*

Ta dùng phương pháp qui nạp:

Với $n = 1$: do $g(1) = f[f(1)] + 1$ nên $g(1) > 1$.

Gọi hai tập cho ban đầu tương ứng là $F$ và $G$, do $F \cup G$ là tập các số nguyên dương mà $f(1) < f(2) < \dots$, $g(1) < g(2) < \dots$, nên $f(1) = 1$.

Vậy $g(1) = f[f(1)] + 1 = f(1) + 1$.

Giả sử bổ đề đúng với $n = k$, tức là:

$$g(k) = f(k) + k.$$

Ta chứng minh bổ đề cũng đúng cho $n = k + 1$.

Ta nhận xét: hai số nguyên dương liên tiếp $t$ và $t + 1$ không thể cùng thuộc $G$ vì nếu ngược lại phải tồn tại số tự nhiên $s$ sao cho $g(s) = t$ và $g(s + 1) = t + 1$, nhưng $g(s + 1) = f[f(s + 1)] + 1$ nên $f[f(s + 1)] = t$, suy ra $t$ thuộc $F \cap G$, vô lí.

Bởi vậy $f(k)$ và $f(k + 1)$ chỉ có thể xảy ra hai trường hợp:

1) $f(k + 1) = f(k) + 1$:

Vì $f[f(k)] + 1 = g(k)$; mà như nhận xét trên, ta có $f[f(k)] + 2 \ne g(k + 1) \Rightarrow f[f(k)] + 2 = f[f(k) + 1]$.

Do đó:

$$\begin{aligned}
g(k + 1) &= f[f(k + 1)] + 1 = f[f(k) + 1] + 1 \\
&= (f[f(k)] + 2) + 1 = g(k) + 2 = f(k) + k + 2 \\
&= f(k + 1) + (k + 1).
\end{aligned}$$

2) $f(k + 1) = f(k) + 2$:

Ta chứng tỏ $f[f(k) + 2] = f[f(k)] + 3$.

Thật vậy: $f[f(k)] + 1 = g(k)$, $f[f(k)] + 2 = f[f(k) + 1]$.

Mà $g(k + 1) = f[f(k + 1)] + 1 = f[f(k) + 2] + 1$. Vậy $g(k + 1) > f[f(k) + 2]$.

Do đó $f[f(k)] + 3 = f[f(k) + 2]$ (đ.p.c.m).

Vậy:

$$\begin{aligned}
g(k + 1) &= f[f(k + 1)] + 1 = f[f(k) + 2] + 1 \\
&= f[f(k)] + 3 + 1 = g(k) + 3 \\
&= f(k) + k + 3 = f(k + 1) + (k + 1).
\end{aligned}$$

Tóm lại ta đã chứng minh được bổ đề đúng với $n = k + 1$. Do đó bổ đề đúng với mọi số tự nhiên $n \ge 1$.

Vì vậy: $g(n) = f[f(n)] + 1 = f(n) + n$, hay $f[f(n)] = f(n) + n - 1$.

Do $f(1) = 1$ nên $g(1) = f[f(1)] + 1 = 2 \Rightarrow f(2) = 3$.

Và:

$$\begin{aligned}
f(3) &= f[f(2)] = f(2) + 2 - 1 = 4 \\
f(4) &= f[f(3)] = f(3) + 3 - 1 = 6 \\
f(6) &= f[f(4)] = f(4) + 4 - 1 = 9 \\
f(9) &= f[f(6)] = f(6) + 6 - 1 = 14 \\
f(14) &= f[f(9)] = f(9) + 9 - 1 = 22 \\
f(22) &= f[f(14)] = f(14) + 14 - 1 = 35 \\
f(35) &= f[f(22)] = f(22) + 22 - 1 = 56 \\
f(56) &= f[f(35)] = f(35) + 35 - 1 = 90 \\
f(90) &= f[f(56)] = f(56) + 56 - 1 = 145.
\end{aligned}$$

Do đó $g(56) = f[f(56)] + 1 = f(90) + 1 = 146$

$\Rightarrow 147 = f(91)$, vì $g$ không nhận 2 giá trị liên tiếp.

$\Rightarrow f(147) = f[f(91)] = f(91) + 91 - 1 = 237$

$\Rightarrow g(91) = f[f(91)] + 1 = f(147) + 1 = 238$

$\Rightarrow 239 = f(148)$, vì $g$ không nhận 2 giá trị liên tiếp

$\Rightarrow f(239) = f[f(148)] = f(148) + 148 - 1 = 386$

$\Rightarrow g(148) = f[f(148)] + 1 = f(239) + 1 = 387$

$\Rightarrow 388 = f(240)$, vì $g$ không nhận 2 giá trị liên tiếp.

Vậy ta tìm ra $f(240) = 388$.

## Bài 4

Gọi $O$ là tâm của đường tròn tiếp xúc với $AB, AC$ nói trong đầu bài. Do tam giác $ABC$ cân ta suy ra $AO$ đi qua trung điểm $H$ của $BC$ và điểm tiếp xúc $F$ của hai đường tròn. $AO$ cũng đi qua trung điểm $O_1$ của $PQ$.

Hạ $O_1 K \perp AB$, ta chỉ cần chứng minh $O_1 K = O_1 H$.

Ta nhận thấy rằng $O_1 K \parallel OP \parallel FB$ và $PO_1 \parallel BH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/106/figures/fig-imo20-bai4.svg' | relative_url }}" alt="Hình minh họa Bài 4 IMO 20: Tam giác cân ABC nội tiếp và đường tròn tiếp xúc AB, AC tại P, Q">
  <figcaption>Minh họa Bài 4</figcaption>
</figure>

Do đó ta có

$$\frac{O_1 K}{FB} = \frac{AO_1}{AF}$$

hay

$$O_1 K = \frac{FB \cdot AO_1}{AF} \tag{1}$$

và

$$\frac{O_1 H}{AH} = \frac{PB}{AB} = \frac{OF}{AF} = \frac{OP}{AF} \implies O_1 H = \frac{AH \cdot OP}{AF} \tag{2}$$

Ta lại có

$$\frac{FB}{OP} = \frac{AB}{AP} = \frac{AH}{AO_1} \implies FB \cdot AO_1 = AH \cdot OP \tag{3}$$

Từ (1), (2), (3) suy ra $O_1 K = O_1 H$ (đ.p.c.m).

## Bài 5

Do $\{a_k\}$ là dãy số nguyên dương phân biệt nên

$$\sum_{k=1}^{n} \frac{1}{a_k} \le \sum_{k=1}^{n} \frac{1}{k}.$$

Nhân 2 vế với $\displaystyle\sum_{k=1}^{n} \frac{1}{k}$ ta có:

$$\left(\sum_{k=1}^{n} \frac{1}{a_k}\right)\left(\sum_{k=1}^{n} \frac{1}{k}\right) \le \left(\sum_{k=1}^{n} \frac{1}{k}\right)^2 \tag{1}$$

Mặt khác áp dụng bất đẳng thức Bunhiacôpski cho các số

$$\sqrt{a_1},\; \frac{\sqrt{a_2}}{2},\; \dots,\; \frac{\sqrt{a_n}}{n},$$

$$\frac{1}{\sqrt{a_1}},\; \frac{1}{\sqrt{a_2}},\; \dots,\; \frac{1}{\sqrt{a_n}},$$

ta có:

$$\left(\sum_{k=1}^{n} \frac{a_k}{k^2}\right)\left(\sum_{k=1}^{n} \frac{1}{a_k}\right) \ge \left(\sum_{k=1}^{n} \frac{1}{k}\right)^2 \tag{2}$$

Từ (1) và (2) ta có:

$$\left(\sum_{k=1}^{n} \frac{a_k}{k^2}\right)\left(\sum_{k=1}^{n} \frac{1}{a_k}\right) \ge \left(\sum_{k=1}^{n} \frac{1}{a_k}\right)\sum_{k=1}^{n} \frac{1}{k}.$$

Chia cả hai vế cho $\displaystyle\sum_{k=1}^{n} \frac{1}{a_k}$ ta có điều phải chứng minh.

Dấu đẳng thức xảy ra chỉ khi: $a_k = k$; $k = 1, 2, \dots, n$.

## Bài 6

Gọi 6 nước là $A, B, C, D, E, F$. Do số hội viên là 1978 nên tồn tại một nước có số hội viên $\ge \left[\dfrac{1978}{6}\right] + 1 = 330$. Giả sử nước đó là $A$ và hội viên của nước đó được đánh số $a_1, a_2, \dots, a_{330}, \dots$ với $a_1 < a_2 < \dots < a_{330} < \dots$

Giả sử không có nước nào có hội viên mà số thứ tự bằng tổng các số thứ tự của hai hội viên nước đó hoặc bằng hai lần số thứ tự của một hội viên nước đó. Ta xét 329 hiệu $a_2 - a_1, a_3 - a_1, \dots, a_{330} - a_1$. Các hiệu này đôi một khác nhau và do giả sử vừa nêu nên chúng không phải là các số thứ tự của hội viên nào ở nước $A$. Vậy chúng là số thứ tự của 329 hội viên của 5 nước còn lại. Vậy tồn tại ít nhất $\left[\dfrac{329}{5}\right] + 1 = 66$ hiệu là số thứ tự của các hội viên thuộc một nước nào đó, chẳng hạn đó là nước $B$; 66 hiệu đó ứng với các số thứ tự $b_1, b_2, \dots, b_{66}$ và $b_1 < b_2 < \dots < b_{66}$.

Ta lại xét các hiệu $b_{66} - b_1, b_{65} - b_1, \dots, b_3 - b_1, b_2 - b_1$, thì do giả sử ban đầu, 65 hiệu này không thể là số thứ tự của hội viên nào nước $B$, cũng như nước $A$. Vậy 65 hiệu này là số thứ tự của 65 hội viên trong 4 nước còn lại, v.v... Cứ tiếp tục như trên, cuối cùng $f_2 - f_1$ không là thứ tự của hội viên nước nào, vô lý vì hội viên của 6 nước được đánh số thứ tự từ 1 đến 1978. Mâu thuẫn đó bác bỏ giả sử ban đầu. Vậy ta có điều phải chứng minh.
