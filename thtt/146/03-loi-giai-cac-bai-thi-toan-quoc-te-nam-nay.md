---
layout: thtt_article
title: "Lời giải các bài thi toán quốc tế năm nay"
slug: "03-loi-giai-cac-bai-thi-toan-quoc-te-nam-nay"
section: "Các kỳ thi toán"
author: "Đoàn Quỳnh"
issue: 146
month: "11–12"
year: 1985
magazine_pages: "6–8"
lang: vi
permalink: /thtt/146/03-loi-giai-cac-bai-thi-toan-quoc-te-nam-nay/
---

## Bài 1 (Anh)

*Cho một đường tròn tâm ở trên cạnh $AB$ của một tứ giác lồi $ABCD$ và tiếp xúc với 3 cạnh còn lại. Chứng minh rằng, nếu tứ giác $ABCD$ nội tiếp, ta có $AD + BC = AB$.*

**Đáp án:** Gọi $O$ là tâm đường tròn tiếp xúc với ba cạnh của $ABCD$, $r$ là bán kính của nó và $G, I$ là chân các đường thẳng góc hạ từ $O$ theo thứ tự xuống $BC, DA$. Bấy giờ:

$$\begin{aligned}
BG &= r\cot B, & CG &= r\cot\frac{C}{2}, & DI &= r\cot\frac{D}{2}, \\
AI &= r\cot A, & OB &= \frac{r}{\sin B}, & OA &= \frac{r}{\sin A}.
\end{aligned}$$

Khẳng định suy ra từ: $B + D = \pi$, $A + C = \pi$,

$$\frac{1 - \cos A}{\sin A} = \tan\frac{A}{2} = \cot\frac{C}{2}, \qquad \frac{1 - \cos B}{\sin B} = \tan\frac{B}{2} = \cot\frac{D}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-03-imo-1985-bai-1.svg' | relative_url }}" alt="Hình minh họa Bài 1 (Anh) — IMO 1985">
  <figcaption>Hình minh họa Bài 1 (Anh)</figcaption>
</figure>

**Lời giải của bạn Dũng:** Lấy điểm $K$ sao cho $I$ thuộc đoạn $AK$ và $IK = CG$, thì hai tam giác $OIK$ và $OGC$ bằng nhau. Ta có:

$$\widehat{AOI} = \frac{\pi}{2} - \widehat{A} = \frac{\pi}{2} - (\pi - \widehat{C}) = -\frac{\pi}{2} + \frac{\widehat{C}}{2} + \frac{\widehat{C}}{2} = -\frac{\pi}{2} + \frac{\widehat{C}}{2} + \frac{\pi}{2} - \widehat{COG}$$

nên $\widehat{AOI} + \widehat{IOK} = \frac{\widehat{C}}{2} = \widehat{OKA}$, do đó tam giác $AOK$ là tam giác cân, $AK = AO$ tức là $AI + CG = AO$. Tương tự như thế, $BG + DI = BO$. Vậy $AD + BC = AB$.

**Lời giải của các bạn Giang, Khánh:** Lấy điểm $E$ thuộc đoạn $AB$ mà $AE = AD$ (dễ thấy có $E$ như thế) thì có: $\widehat{DEA} = (\pi - \widehat{A})/2 = \widehat{C}/2$ nên tứ giác $OECD$ nội tiếp được; từ đó,

$$\widehat{CEB} = \frac{\widehat{D}}{2} = \frac{\pi - \widehat{EBC}}{2} = \frac{\widehat{CEB} + \widehat{BCE}}{2}$$

nên $\widehat{CEB} = \widehat{BCE}$, vậy $EB = BC$.

## Bài 2 (Úc)

*Giả sử $n$ là một số tự nhiên, $k$ là một số nguyên tố với $n$, $1 \le k \le n - 1$, $M$ là tập hợp $\{1, 2, \dots, n - 1\}$. Mỗi phần tử của $M$ được tô bằng một trong hai màu trắng hoặc xanh. Ta giả sử:*
1. *Với mọi $i$ của $M$, $i$ và $n - i$ có cùng màu.*
2. *Với mọi $i$ của $M$, $i \ne k$, $i$ và $|i - k|$ có cùng màu.*

*Chứng minh tất cả các phần tử của $M$ có cùng màu.*

**Đáp án:** Ta chứng minh rằng với mỗi $a \in M$, $a > 1$, có số $b < a$ mà $a$ và $b$ có cùng màu, bấy giờ mọi số của $M$ có màu của số $1$.

Nếu $n = 3$, khẳng định hiển nhiên đúng: $1$ và $2 = 3 - 1$ có cùng màu do điều kiện 1).

Giả sử $n > 3$ và giả sử khẳng định đã đúng với mọi tập ít hơn $n$ phần tử. Ta viết $a \sim b$ nếu $a$ và $b$ có cùng màu. Nếu $k$ là $1$ thì $a \sim a - 1$ với mọi $a > 1$.

Giả sử $k > 1$, $n = kj + r$, $0 < r < k$, $j > 0$. Bấy giờ $(k, r) = 1$. Rõ ràng với mọi $a > k$, $a \sim a - k$ với điều kiện 2). Vậy, do điều kiện 1),

$$k \sim n - k = (j - 1)k + r \sim (j - 2)k + r \sim \dots \sim r < k.$$

Chúng ta hãy chứng minh rằng $M' = \{1, 2, \dots, k - 1\}$, với tô màu cảm sinh từ tô màu của $M$, cũng thỏa mãn các điều kiện 1) và 2), trong đó thay $k$ bởi $r$:

1. Nếu $a < k$ thì $a \sim k - a$ bởi điều kiện 2);
2. Do 1), $a \sim n - a$ và do 2),

$$n - a = kj + r - a = (j - 1)k + k - (a - r) \sim \dots \sim k - (a - r) \sim |k - (k - (a - r))| = |a - r|.$$

Vậy theo giả thiết quy nạp, $a \sim b < a$ với mọi $a < k$. Nhưng điều đó chứng tỏ rằng với mọi $a$, $1 < a < n$, có số $b < a$ mà $a \sim b$ như đòi hỏi.

**Lời giải của cô Hoàng Xuân Sính:** Với mỗi số nguyên $a$, đặt $\bar{a}$ là số dư khi chia $a$ cho $n$, và ký hiệu $\mathbb{Z}_n = \{0, 1, \dots, n - 1\}$ thì có thể coi phép tô màu đã cho xác định ánh xạ $f: \mathbb{Z}_n \setminus \{0\} \to \mathbb{Z}_2 = \{\text{trắng, xanh}\}$.

Điều kiện 1) cho i) $f(\bar{a}) = f(\overline{-a})$ với mọi $a \in \mathbb{Z}$ (không chia hết cho $n$).

Điều kiện 2) và i) cho ii) $f(\bar{a}) = f(\overline{a - k})$ với mọi $a \in \mathbb{Z}$ (sao cho $\bar{a} \ne 0, \bar{k}$). Vậy với mọi số nguyên $m$, do ii), có:

$$f(\overline{(m + 1)k}) = f(\overline{(m + 1)k - k}) = f(\overline{mk}).$$

Vì $(k, n) = 1$, tập $\{\overline{mk} \mid m \in \mathbb{Z}\} = \mathbb{Z}_n$; vậy $f(\mathbb{Z}_n \setminus \{0\})$ là tập chỉ có một phần tử.

## Bài 3 (Hà Lan)

*Nếu $P$ là đa thức với hệ số nguyên*

$$a_0 + a_1 x + a_2 x^2 + \dots + a_k x^k$$

*ta ký hiệu bằng $w(P)$ số các hệ số $a_j$ sao cho $a_j$ là một số lẻ. Với mọi $i$ nguyên dương hay bằng $0$ ta đặt $Q_i = (1 + x)^i$. Chứng minh rằng, với mọi họ hữu hạn những số nguyên $i_1, i_2, \dots, i_n$ sao cho $0 \le i_1 < i_2 < \dots < i_n$, ta có:*

$$w(Q_{i_1} + Q_{i_2} + \dots + Q_{i_n}) \ge w(Q_{i_1}).$$

**Đáp án:** Nếu $k = 2^m$ thì $(1 + x)^k = 1 + r(x) + x^k$, trong đó $r$ là một đa thức với hệ số chẵn. Vậy nếu bậc của đa thức $P$ bé hơn $k = 2^m$ thì

$$w(Q_k \cdot P) = 2w(P). \tag{*}$$

Bây giờ ta chứng minh bất đẳng thức trong đề bài bằng quy nạp theo $i_n$.

Nếu $i_n = 0$ hay $1$ thì bất đẳng thức là tầm thường.

Giả sử bất đẳng thức đúng với mọi dãy $0 \le i_1 < i_2 < \dots < i_n$ mà $i_n < 2^m$ ($m \ge 1$). Bây giờ xét dãy $0 \le i_1 < i_2 < \dots < i_n$ mà $2^m \le i_n < 2^{m+1}$. Xét hai trường hợp:

i) $i_1 \ge 2^m$. Bấy giờ dùng $(*)$ và giả thiết quy nạp, suy ra ngay bất đẳng thức cần chứng minh.

ii) $i_1 < 2^m$. Bấy giờ, đặt $k = 2^m$ và viết

$$\begin{aligned}
P(x) &= (a_0 + a_1 x + \dots + a_{k-1} x^{k-1}) + (1 + x)^k(b_0 + b_1 x + \dots + b_{k-1} x^{k-1}) \\
&= \sum_{i=0}^{k-1} a_i x^i + \sum_{i=0}^{k-1} b_i x^i + x^k \sum_{i=0}^{k-1} b_i x^i + R(x)
\end{aligned}$$

trong đó mọi hệ số của đa thức $R$ là chẵn. Khi tính $w(P)$, mỗi $a_i$ lẻ (trong tổng thứ nhất) mà có $b_i$ tương ứng (trong tổng thứ hai) cũng lẻ thì lại có hệ số $b_i$ lẻ trong tổng thứ ba, do đó

$$w(P) \ge w\!\left(\sum_{i=0}^{k-1} a_i x^i\right).$$

Nhưng theo giả thiết quy nạp, $w\!\left(\sum_{i=0}^{k-1} a_i x^i\right) \ge w(Q_{i_1})$, nên suy ra kết luận.

## Bài 4 (Mông Cổ)

*Cho tập hợp $M$ gồm $1985$ số nguyên dương phân biệt, mỗi số có các ước nguyên tố nhỏ hơn $26$. Chứng minh ta có thể tìm được $4$ phần tử phân biệt của $M$ sao cho tích của chúng là lũy thừa bậc $4$ của một số nguyên.*

**Đáp án:** Mỗi số $x_j$ trong $M$ có dạng $\prod_{i=1}^{9} p_i^{a_{ij}}$, $a_{ij}$ nguyên không âm, trong đó $p_1, p_2, \dots, p_9$ là các số nguyên tố bé hơn $26$. Tích số $x_j x_k$ là một số chính phương khi và chỉ khi $a_{ij} + a_{ik} \equiv 0 \pmod{2}$ với mọi $i = 1, 2, \dots, 9$. Vì số các bộ $9$ số modulo $2$ là $2^9$ nên mọi tập con của $M$ gồm ít nhất $2^9 + 1 = 513$ số phải chứa hai số mà tích là một số chính phương. Vậy xuất phát từ $M$ và bằng cách nhặt dần từng cặp số như thế, ta được $(1985 - 513)/2 = 736 > 513$ cặp số như vậy. Xét các căn bậc 2 của hơn $513$ tích các cặp số vừa nhặt ra đó và lặp lại lý luận trên, suy ra điều cần chứng minh.

## Bài 5 (Liên Xô)

*Cho tam giác $ABC$. Một vòng tròn tâm $O$ đi qua các điểm $A$ và $C$ và lại cắt các đoạn $AB$ và $BC$ theo thứ tự tại hai điểm phân biệt $K$ và $N$. Ta giả sử các vòng tròn ngoại tiếp của các tam giác $ABC$ và $KBN$ cắt nhau tại đúng hai điểm phân biệt $B$ và $M$. Chứng minh góc $\widehat{OMB}$ vuông.*

**Đáp án:** Gọi $P$ là giao điểm của các đường thẳng $KN$ và $AC$ (các đường thẳng này không thể song song vì các đường tròn ngoại tiếp $ABC$ và $KBN$ cắt nhau tại hai điểm phân biệt); có thể giả sử $A$ thuộc đoạn $PC$.

Giả sử $BP$ cắt đường tròn ngoại tiếp $KBN$ tại $B$ và $M'$. Bấy giờ $CNM'P$ là một tứ giác nội tiếp vì $\widehat{NM'B} = \widehat{BKN} = \widehat{ACB}$. Từ đó $M'$ phải thuộc đường tròn $(ABC)$ vì $\widehat{BM'C} = \widehat{BM'N} + \widehat{NM'C} = \widehat{BKN} + \widehat{NPC} = \widehat{BAC}$. Vậy $M' = M$.

Đặt $|OA| = a$, $|OB| = b$, $|OP| = p$ thì có:

$$\lvert BM\rvert \cdot \lvert BP\rvert = \lvert BN\rvert \cdot \lvert BC\rvert = b^2 - a^2,$$

$$\lvert PM\rvert \cdot \lvert PB\rvert = \lvert PN\rvert \cdot \lvert PK\rvert = p^2 - a^2.$$

Từ đó, do $|BP|^2 = |BM||BP| + |MP||BP| = b^2 + p^2 - 2a^2$ suy ra:

$$\lvert BM\rvert^2 = \frac{(b^2 - a^2)^2}{b^2 + p^2 - 2a^2}, \qquad \lvert PM\rvert^2 = \frac{(p^2 - a^2)^2}{b^2 + p^2 - 2a^2}.$$

Vậy $|BM|^2 - |PM|^2 = b^2 - p^2 = |OB|^2 - |OP|^2$, do đó $OM$ thẳng góc với $BP$.

*Chú ý:* Bạn Vũ có đơn giản phần đầu của chứng minh trong đáp án bằng nhận xét: các đường thẳng $AC, BM, KN$ đồng quy tại tâm đẳng phương $P$ của ba đường tròn đang xét.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/146/figures/fig-04-imo-1985-bai-5.svg' | relative_url }}" alt="Hình minh họa Bài 5 (Liên Xô) — IMO 1985">
  <figcaption>Hình minh họa Bài 5 (Liên Xô)</figcaption>
</figure>

**Lời giải của bạn Dũng:** Gọi $I$ là tâm của đường tròn $\gamma$ ngoại tiếp $ABC$ và $J$ là tâm của đường tròn $\gamma'$ ngoại tiếp $BMKN$. Gọi $Bt'$ là tiếp tuyến của đường tròn $\gamma'$ tại $B$ thì $\widehat{t'BM}$ (xem hình vẽ) $= \widehat{BNK} = \widehat{BAC}$, do đó $Bt'$ song song với $AC$ mà $OI$ là trung trực của đoạn $AC$ nên $BJ$ song song với $OI$; xét $Bt$ là tiếp tuyến của $\gamma$ tại $B$ thì lý luận tương tự chứng tỏ $BI$ song song với $OJ$. Vậy $OIBJ$ là một hình bình hành; giao điểm $L$ của các đường chéo $BO$ và $IJ$ là trung điểm của đoạn $BO$. Do $IJ$ là trung trực của đoạn $BM$ nên $LB = LM$. Từ đó tam giác $OMB$ vuông tại $M$.

## Bài 6 (Thụy Điển)

*Với mọi số thực $x_1$, dãy $(x_n)_{n \ge 1}$ được xác định bởi công thức quy nạp: $x_{n+1} = x_n(x_n + 1/n)$ với $n \ge 1$. Chứng minh có một và chỉ một số thực $x_1$ sao cho dãy $(x_n)_{n \ge 1}$ thỏa mãn: $0 < x_n < x_{n+1} < 1$ với mọi $n \ge 1$.*

**Đáp án:** Đặt $x_n = f_n(x_1)$ thì được hàm số $f_n(x)$ (với mỗi số nguyên $n \ge 1$). Khẳng định của đề bài tương đương với khẳng định: có một và chỉ một $a$ để $1 - 1/n < f_n(a) < 1$, với mọi $n$.

Mỗi $f_n$ là một hàm đa thức với hệ số dương nên là tăng và dương trên $\mathbb{R}^+$. Dễ dàng chứng minh bằng quy nạp theo $n$ rằng với $x > y > 0$ thì $f_n(x) - x > f_n(y) - y > 0$ (với mọi $n$ nguyên $\ge 1$).

Với mọi $n$ nguyên $> 1$, có $a_n > 0$ duy nhất mà $f_n(a_n) = 1 - 1/n$ và có $b_n > 0$ duy nhất mà $f_n(b_n) = 1$, và rõ ràng $b_n > a_n$.

Do $f_{n+1}(a_n) = f_n(a_n)[f_n(a_n) + 1/n] = (1 - 1/n)\cdot 1 = f_n(a_n)$ còn $f_{n+1}(a_{n+1}) = 1 - 1/(n + 1) > 1 - 1/n = f_n(a_n)$ nên $a_{n+1} > a_n$.

Do $f_{n+1}(b_n) = 1 + 1/n > f_{n+1}(b_{n+1})$ nên $b_{n+1} < b_n$.

Mặt khác, $0 < b_n - a_n < f_n(b_n) - f_n(a_n) = 1/n$, nên các dãy $\{a_n\}$ và $\{b_n\}$ có giới hạn chung $a = \lim_{k \to \infty} a_k = \lim_{k \to \infty} b_k$, $a_n < a < b_n$ với mọi $n$.

Rõ ràng $a$ đó thỏa mãn đòi hỏi nói trên.

Mặt khác, với mọi $a' \ne a$, có một $a_n$ hay một $b_n$ nằm giữa $a$ và $a'$, do đó hoặc $f_n(a') < 1 - 1/n$ hoặc $f_n(a') > 1$. Từ đó suy ra tính duy nhất của $a$ thỏa mãn đòi hỏi.
