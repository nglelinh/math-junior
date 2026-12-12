---
layout: thtt_article
title: "Lời giải bài thi Toán quốc tế lần thứ 42 – năm 2001"
slug: "05-loi-giai-bai-thi-toan-quoc-te-lan-thu-42-nam-2001"
section: "Các kì thi toán"
author: "Vũ Đình Hòa (Trưởng đoàn Việt Nam thi Toán quốc tế lần thứ 42)"
issue: 296
month: "02"
year: 2002
magazine_pages: "8–9, tiếp tr. 11"
pages: "8–9, 11"
lang: vi
permalink: /thtt/296/05-loi-giai-bai-thi-toan-quoc-te-lan-thu-42-nam-2001/
---

**Bài 1.** *Cho $ABC$ là một tam giác nhọn với tâm đường tròn ngoại tiếp $O$. Điểm $P$ là chân đường cao hạ từ $A$ xuống $BC$. Giả sử rằng $\widehat{BCA} \ge \widehat{ABC} + 30^\circ$. Hãy chứng minh rằng $\widehat{CAB} + \widehat{COP} < 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-05-imo-bai1.svg' | relative_url }}" alt="Hình minh họa Bài 1 IMO 2001">
</figure>

**Lời giải.** Đặt $\alpha = \widehat{COP}$, $\beta = \widehat{ABC}$, $\gamma = \widehat{BCA}$. Gọi $K$ và $Q$ là điểm đối xứng của $A$ và $P$ tương ứng qua trung trực của $BC$. Gọi $R = OA = OB = OC = OK$. Ta có $QP = KA$ bởi vì $KQPA$ là hình chữ nhật. Lưu ý rằng:
$$\widehat{AOK} = \widehat{AOB} - \widehat{KOB} = \widehat{AOB} - \widehat{AOC} = 2\gamma - 2\beta \ge 60^\circ.$$
Từ điều này và từ $OA = OK$ suy ra rằng $KA \ge R$ và $QP \ge R$. Do bất đẳng thức tam giác ta có:
$$OP + R = OQ + OC > QC = QP + PC \ge R + PC.$$
Từ đó $OP > PC$, và do đó $\widehat{PCO} > \widehat{COP}$. Bởi vì $\widehat{CAB} = \dfrac{1}{2}\widehat{BOC} = \dfrac{1}{2}(180^\circ - 2\widehat{PCO}) = 90^\circ - \widehat{PCO}$, cho nên ta có:
$$\widehat{CAB} + \widehat{COP} < \widehat{CAB} + \widehat{PCO} = 90^\circ.$$

**Bài 2.** *Chứng minh rằng:*
$$\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} \ge 1$$
*cho mọi số thực dương $a, b$ và $c$.*

**Lời giải.** Trước hết ta chứng minh rằng:
$$\frac{a}{\sqrt{a^2 + 8bc}} \ge \frac{a^{4/3}}{a^{4/3} + b^{4/3} + c^{4/3}}. \qquad (1)$$
$$(1) \iff (a^{4/3} + b^{4/3} + c^{4/3})^2 \ge a^{2/3}(a^2 + 8bc).$$
Từ BĐT Côsi, ta có:
$$(a^{4/3} + b^{4/3} + c^{4/3})^2 - (a^{4/3})^2 = (b^{4/3} + c^{4/3})(a^{4/3} + a^{4/3} + b^{4/3} + c^{4/3}) \ge 2b^{2/3}c^{2/3} \cdot 4a^{2/3}b^{1/3}c^{1/3} = 8a^{2/3}bc,$$
do đó $(a^{4/3} + b^{4/3} + c^{4/3})^2 \ge (a^{4/3})^2 + 8a^{2/3}bc = a^{2/3}(a^2 + 8bc)$, suy ra (1).

Một cách tương tự, ta có:
$$\frac{b}{\sqrt{b^2 + 8ca}} \ge \frac{b^{4/3}}{a^{4/3} + b^{4/3} + c^{4/3}} \quad \text{và} \quad \frac{c}{\sqrt{c^2 + 8ab}} \ge \frac{c^{4/3}}{a^{4/3} + b^{4/3} + c^{4/3}}.$$
Cộng theo từng vế ba BĐT này ta nhận được BĐT ở đề bài.

**Bài 3.** *Có hai mươi mốt thí sinh nữ và hai mươi mốt thí sinh nam tham gia một kỳ thi toán. Mỗi thí sinh đã giải được nhiều nhất là sáu bài toán. Với mỗi thí sinh nữ và mỗi thí sinh nam, có ít nhất một bài toán được giải bởi cả hai thí sinh này. Chứng minh rằng có một bài toán được giải bởi ít nhất ba thí sinh nữ và bởi ít nhất ba thí sinh nam.*

**Lời giải.** Ta kí hiệu tập hợp các thí sinh nữ là $G$, tập hợp các thí sinh nam là $B$ và tập hợp các bài toán là $P$. Với mỗi bài toán $p$ ta kí hiệu $G(p)$ là tập hợp các thí sinh nữ giải được bài toán $p$ và tương tự $B(p)$ là tập hợp các thí sinh nam giải được bài toán $p$.

Giả sử rằng với mỗi bài toán $p \in P$ hoặc $|G(p)| \le 2$ hoặc $|B(p)| \le 2$. Cho mỗi $p \in P$, ta quy ước $p$ có màu đỏ nếu $|G(p)| \le 2$ và quy ước rằng $p$ có màu đen nếu như ngược lại. Bằng cách đó, nếu $p$ có màu đỏ thì $|G(p)| \le 2$ và nếu $p$ có màu đen thì $|B(p)| \le 2$.

Xét một bàn cờ có $21$ hàng và $21$ cột, mỗi hàng tương ứng với một thí sinh nữ, và mỗi cột tương ứng với một thí sinh nam. Với mỗi $g \in G$ và $b \in B$, tô màu của ô tương ứng $(g, b)$ bởi cách sau: chọn $p \in P(g) \cap P(b)$ và tô màu của $p$ cho ô này. (Theo điều kiện thứ hai của đề bài ta luôn có một cách chọn như vậy.) Ta gọi *phần nguyên trên* của số thực $x$ là số nguyên nhỏ nhất mà không nhỏ hơn $x$, kí hiệu là $\lceil x \rceil$, nghĩa là $\lceil x \rceil - 1 < x \le \lceil x \rceil$. Theo nguyên lí Dirichlet, có một trong hai màu đen hoặc đỏ là màu của ít nhất $\lceil \frac{441}{2} \rceil = 221$ ô, không mất tổng quát là có ít nhất $221$ ô màu đen. Khi đó có ít nhất một hàng có ít nhất $\lceil \frac{221}{21} \rceil = 11$ ô màu đen.

Giả sử rằng hàng tương ứng với $g \in G$ có ít nhất $11$ ô màu đen. Khi đó cho mỗi một trong số $11$ ô đen, số bài toán (màu đen) tương ứng với các ô này chỉ được giải bởi không quá $2$ thí sinh nam. Bởi vì $\lceil \frac{11}{2} \rceil = 6$, cho nên số các bài toán khác nhau được giải bởi $g$ đúng bằng $6$. Theo điều kiện thứ nhất của đề bài, $g$ chỉ giải được đúng $6$ vấn đề này. Vì chỉ có không quá $2$ nam giải được mỗi bài toán này, nên tổng số các thí sinh nam giải các bài toán giải được của $g$ không vượt quá $12$, mâu thuẫn với giả thiết thứ hai của đề bài. Cũng bằng cách tương tự, ta có một mâu thuẫn nếu như có ít nhất $221$ ô màu đỏ. Do đó tồn tại $p \in P$ sao cho $|G(p)| \ge 3$ và $|B(p)| \ge 3$.

*Lưu ý:* Gốc của bài toán này chính là bài toán đồ thị về chỉ số Ramsey.

**Bài 4.** *Cho trước một số nguyên lẻ $n$ lớn hơn $1$ và các số nguyên $k_1, k_2, \dots, k_n$. Với mỗi hoán vị $a = (a_1, a_2, \dots, a_n)$ trong số $n!$ hoán vị của $1, 2, \dots, n$, ta đặt:*
$$S(a) = \sum_{i=1}^n k_i a_i.$$
*Chứng minh rằng tồn tại hai hoán vị $b$ và $c$, $b \ne c$, sao cho $n!$ là một ước số của $S(b) - S(c)$.*

**Lời giải.** Gọi $\sum S(a)$ là tổng của $S(a)$ cho tất cả $n!$ các hoán vị $a = (a_1, a_2, \dots, a_n)$. Ta tính $\sum S(a)$ theo hai cách khác nhau, một cách dựa trên giả sử là kết luận của bài toán là sai, rồi suy ra mâu thuẫn khi $n$ là số lẻ.

*Cách thứ nhất.* Trong tổng $\sum S(a)$, $k_1$ được tính lặp trong mỗi giai thừa với mỗi giá trị cố định $a_1 \in \{1, \dots, n\}$ đúng $(n - 1)!$ lần. Vậy hệ số của $k_1$ trong tổng $\sum S(a)$ là:
$$(n - 1)!(1 + 2 + \dots + n) = \frac{(n + 1)!}{2}.$$
Tương tự, với mỗi hệ số $k_i$ ta có hệ số của $k_i$ trong $\sum S(a)$ là $\dfrac{(n + 1)!}{2}$. Do đó:
$$\sum S(a) = \frac{(n + 1)!}{2}\sum_{i=1}^n k_i. \qquad (1)$$

*Cách thứ hai.* Giả sử $n!$ không là một ước của $S(a) - S(b)$ cho mọi $a \ne b$, thì mỗi $S(a)$ phải có một số dư khác nhau trong phép chia cho $n!$. Do có đúng $n!$ hoán vị, nên các số dư này phải đúng bằng $0, 1, 2, \dots, n! - 1$. Do $0 + 1 + 2 + \dots + (n! - 1) = \dfrac{(n! - 1)n!}{2}$, nên:
$$\sum S(a) \equiv \frac{(n! - 1)n!}{2} \pmod{n!}. \qquad (2)$$
Kết hợp (1) và (2) ta có:
$$\frac{(n + 1)!}{2}\sum_{i=1}^n k_i \equiv \frac{(n! - 1)n!}{2} \pmod{n!}. \qquad (3)$$
Bây giờ, cho $n$ lẻ ($n > 1$), vế trái của (3) có số dư khi chia cho $n!$ bằng $0$, trong khi đó với $n > 1$ vế phải không có số dư $0$ trong phép chia này (chú ý $n! - 1$ là số lẻ), ta có mâu thuẫn. Vậy điều giả sử ở cách thứ hai là sai.

**Bài 5.** *Trong một tam giác $ABC$ có $AP$ là phân giác trong của góc $\widehat{BAC}$ (điểm $P$ nằm trên cạnh $BC$) và $BQ$ là phân giác trong của góc $\widehat{ABC}$ (điểm $Q$ nằm trên $CA$). Biết rằng $\widehat{BAC} = 60^\circ$ và $AB + BP = AQ + QB$. Các góc của tam giác $ABC$ có thể nhận những giá trị nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/296/figures/fig-05-imo-bai5.svg' | relative_url }}" alt="Hình minh họa Bài 5 IMO 2001">
</figure>

**Lời giải.** Kí hiệu các góc của tam giác $ABC$ tại các đỉnh $A, B$ lần lượt là $\alpha = 60^\circ$ và $\beta$. Kéo dài $AB$ tới điểm $P'$ sao cho $BP' = BP$, và dựng $P''$ trên $AQ$ sao cho $AP'' = AP'$. Khi đó $BP'P$ là một tam giác cân với góc đáy $\beta/2$. Từ $AQ + QP'' = AB + BP' = AB + BP = AQ + QB$, suy ra rằng $QP'' = QB$. Do $AP'P''$ là tam giác đều và $AP$ là phân giác của góc $A$, ta có $PP' = PP''$.

Ta sẽ chứng minh các điểm $B, P, P''$ thẳng hàng.

Giả sử ngược lại rằng $BPP''$ là tam giác (không suy biến). Ta có $\widehat{PBQ} = \widehat{PP'B} = \widehat{PP''Q} = \beta/2$. Khi đó ta có hình trên (hoặc điểm $P$ và điểm $Q$ nằm về hai phía của $BP''$). Trong trường hợp nào cũng dẫn đến $BP = PP'' = PP'$, và tam giác $BPP'$ là tam giác đều, do đó có $\beta/2 = 60^\circ$ và $\alpha + \beta = 60^\circ + 120^\circ = 180^\circ$. Điều này không xảy ra. Vậy các điểm $B, P, P''$ thẳng hàng và do đó $P''$ trùng với $C$.

Do tam giác $BQC$ (tức là $BQP''$) là tam giác cân, ta có $120^\circ - \beta = \widehat{ACB} = \beta/2$, suy ra $\beta = 80^\circ$ và $\widehat{ACB} = 40^\circ$.

**Bài 6.** *Cho $a, b, c, d$ là các số nguyên với $a > b > c > d > 0$. Giả sử rằng:*
$$ac + bd = (b + d + a - c)(b + d - a + c).$$
*Chứng minh rằng $ab + cd$ không phải là số nguyên tố.*

**Lời giải.** Đẳng thức $ac + bd = (b + d + a - c)(b + d - a + c)$ tương đương với:
$$a^2 - ac + c^2 = b^2 + bd + d^2. \qquad (1)$$
Bằng biến đổi đơn giản từ (1) ta nhận được đẳng thức:
$$(ac + bd)(a^2 - ac + c^2) = (ab + cd)(ad + bc). \qquad (2)$$
Từ $(a - d)(b - c) > 0$ và $(a - b)(c - d) > 0$ suy ra:
$$ab + cd > ac + bd > ad + bc. \qquad (3)$$
Giả sử rằng $ab + cd$ là số nguyên tố. Khi đó từ (3) ta có các số $ab + cd$ và $ac + bd$ nguyên tố cùng nhau. Từ (2) suy ra rằng $ac + bd$ là ước số của $ad + bc$. Điều này không thể xảy ra do (3). Vậy $ab + cd$ không thể là số nguyên tố.
