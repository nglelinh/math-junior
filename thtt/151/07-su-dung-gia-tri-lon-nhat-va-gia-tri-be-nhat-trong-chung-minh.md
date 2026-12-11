---
layout: thtt_article
title: "Sử dụng giá trị lớn nhất và giá trị bé nhất trong chứng minh"
slug: "07-su-dung-gia-tri-lon-nhat-va-gia-tri-be-nhat-trong-chung-minh"
section: "Trao đổi với bạn đọc"
author: "Lê Đình Thịnh"
issue: 151
month: "9–10"
year: 1986
magazine_pages: "14–15"
lang: vi
permalink: /thtt/151/07-su-dung-gia-tri-lon-nhat-va-gia-tri-be-nhat-trong-chung-minh/
---

Trong các kỳ thi vào Đại học thường gặp các bài toán mà nếu dùng giá trị lớn nhất và giá trị bé nhất của hàm số $y$ (gọi tắt là $y_{\max}$ và $y_{\min}$) thì cách giải bài toán sẽ trở nên đơn giản hơn nhiều.

## Các thí dụ minh họa

**Thí dụ 1** *(Đề thi Đại học A – B – D / 1985)*: Tìm $m$ để cho hàm số

$$y = 2mx - 2\cos^2 x - m\sin x\cos x + \frac{1}{4}\cos^2 2x$$

luôn luôn đồng biến.

*Giải:* Hàm số xác định với mọi $x$:

$$y' = 2m + 2\sin 2x - m\cos 2x - \frac{1}{2}\sin 4x = (m + \sin 2x)(2 - \cos 2x).$$

Để hàm số luôn luôn đồng biến, cần và đủ là $y' \ge 0\ \forall x$. Vì $2 - \cos 2x > 0\ \forall x$, nên chỉ cần tìm $m$ để $g(x) = m + \sin 2x \ge 0\ \forall x$ là đủ. Muốn vậy $g_{\min} = m - 1 \ge 0$ hay $m \ge 1$.

**Thí dụ 2** *(Đề thi Đại học A / 1978)*: Hãy tìm tất cả các giá trị của $m$ để

$$\cos 2x + m\cos x + 4 \ge 0 \qquad \forall x.$$

*Giải:* Gọi vế trái là $y$ và đặt $t = \cos x$, $-1 \le t \le 1$, ta được hàm số xác định với mọi $t \in [-1, 1]$:

$$y = 2t^2 + mt + 2, \qquad -1 \le t \le 1.$$

$y' = 4t + m = 0$ khi $t = -m/4$. Vậy để $y \ge 0\ \forall x$ chỉ cần $y_{\min} \ge 0\ \forall t \in [-1, 1]$ là đủ. Ta có:

1. Nếu $-m/4 < -1$ ($m > 4$) thì $y_{\min} = y(-1) = 4 - m \ge 0 \Leftrightarrow m \le 4$, mâu thuẫn với $m > 4$.
2. Nếu $-m/4 > 1$ ($m < -4$) thì $y_{\min} = y(1) = 4 + m \ge 0 \Leftrightarrow m \ge -4$, mâu thuẫn với $m < -4$.
3. Nếu $-1 \le -m/4 \le 1$ ($-4 \le m \le 4$) thì $y_{\min} = y(-m/4) = 2 - \dfrac{m^2}{8} \ge 0 \Rightarrow m^2 \le 16 \Rightarrow -4 \le m \le 4$.

Vậy để $y \ge 0\ \forall x$ thì $-4 \le m \le 4$.

**Thí dụ 3:** Chứng minh rằng

$$4\cos 8x + 8\cos 4x + \cos x \ge -7 \qquad \forall x.$$

*Giải:* Xét $y = 4\cos 8x + 8\cos 4x$. Đặt $t = \cos 4x$, $-1 \le t \le 1$, khi đó $y = 8t^2 + 8t - 4$, $-1 \le t \le 1$. Đây là parabol quay bề lõm về phía trên, có đỉnh $t = -1/2$, nên $y_{\min} = y(-1/2) = -6$.

Vậy $y = 4\cos 8x + 8\cos 4x \ge y_{\min} = -6\ \forall x$, và $4\cos 8x + 8\cos 4x + \cos x \ge -6 - 1 = -7\ \forall x$.

**Thí dụ 4:** Với $m$ nào thì hàm số $y = \dfrac{1}{3}x^3 + m(x + 1)$ đồng biến khi $x > 5$?

*Giải:* Ta có $y' = x^2 + m$. Để hàm số đồng biến khi $x > 5$, cần và đủ là $y' \ge 0\ \forall x > 5$. Muốn vậy $y'_{\min} \ge 0$ khi $x > 5$ là đủ. Vì $y'$ là parabol quay bề lõm về phía trên, có đỉnh tại điểm $x = 0$, nên $y'$ đồng biến khi $x > 5$ và $y'_{\min} = y'(5) = 25 + m \ge 0 \Rightarrow m \ge -25$.

**Thí dụ 5:** Giải phương trình

$$(2 + \sin x)(6 - \sin x) = 16 \cdot 10^{|y|}.$$

*Giải:* Gọi vế trái là $g$ và đặt $t = \sin x$, $-1 \le t \le 1$, ta được $g = (2 + t)(6 - t) = -t^2 + 4t + 12$. Đây là một parabol quay bề lõm về phía dưới, có đỉnh tại điểm $t = 2$, nên trên đoạn $-1 \le t \le 1$ hàm $g$ đồng biến, do đó $g_{\max} = g(1) = 15$. Vậy $g \le g_{\max} = 15\ \forall x$. Còn vế phải là hàm đồng biến theo $|y|$, đạt giá trị bé nhất là $16$ khi $|y| = 0$.

Vậy $16 \cdot 10^{|y|} \ge 16 > 15 \ge g$. Bởi vậy phương trình vô nghiệm.

**Thí dụ 6:** Chứng minh rằng trong mọi tam giác ta đều có

$$a^2 + b^2 + c^2 \ge 4S\sqrt{3}$$

trong đó $a, b, c$ là các cạnh, $S$ là diện tích tam giác. Khi nào xảy ra dấu đẳng thức?

*Giải:* Theo công thức $S = \dfrac{1}{2}ab\sin C$ và công thức hàm số côsin $c^2 = a^2 + b^2 - 2ab\cos C$, ta được:

$$2(a^2 + b^2) - 2ab\cos C \ge 2ab\sin C\sqrt{3}$$

hay

$$a^2 + b^2 - 2ab\left(\frac{1}{2}\cos C + \frac{\sqrt{3}}{2}\sin C\right) \ge 0 \Leftrightarrow a^2 + b^2 - 2ab\cos(C - 60^\circ) \ge 0.$$

Muốn vậy giá trị bé nhất của vế trái phải $\ge 0$. Giá trị bé nhất đạt được khi $\cos(C - 60^\circ) = 1$, tức là

$$a^2 + b^2 - 2ab = (a - b)^2 \ge 0 \quad \text{(đúng)}.$$

Dấu đẳng thức đạt được khi $a = b$ và $\cos(C - 60^\circ) = 1 \Leftrightarrow C - 60^\circ = 0 \Leftrightarrow C = 60^\circ$. Vậy dấu đẳng thức đạt được khi tam giác là tam giác đều.

**Thí dụ 7:** $ABC$ là tam giác có các góc đều bé hơn $120^\circ$. Xét tất cả các hình chóp tam giác $S.ABC$ có chung đáy $ABC$ và có cùng thể tích. Hãy xác định hình chóp có tổng các cạnh bé nhất.

*Giải:* Vì các hình chóp chung đáy nên chỉ cần xác định hình chóp có tổng các cạnh $SA + SB + SC$ bé nhất là đủ. Gọi $H$ là chân đường cao $SH$, khi đó ta chỉ cần tìm hình chóp có tổng các hình chiếu $HA + HB + HC$ bé nhất là đủ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/151/figures/fig-08-thi-du-7-fermat.svg' | relative_url }}" alt="Hình vẽ Thí dụ 7: Điểm Fermat O và tam giác đều A'B'C'">
  <figcaption>Hình vẽ Thí dụ 7: Điểm $O$ nhìn các cạnh $\triangle ABC$ dưới góc $120^\circ$ và tam giác đều $A'B'C'$.</figcaption>
</figure>

Vì các góc của tam giác $ABC$ đều bé hơn $120^\circ$, nên tồn tại duy nhất một điểm $O$ trong tam giác nhìn các cạnh đều dưới một góc bằng $120^\circ$ (bạn đọc tự chứng minh). Hình chóp cần tìm là hình chóp có chân đường cao $H$ trùng với điểm $O$.

Thật vậy, qua $A, B, C$ kẻ các đường thẳng tương ứng vuông góc với $OA, OB, OC$ tạo thành $\triangle A'B'C'$, khi đó tam giác $A'B'C'$ là tam giác đều.

- Nếu $H \equiv O$ thì $HA + HB + HC = OA + OB + OC = h$, với $h$ là đường cao tam giác đều $A'B'C'$.
- Nếu $H$ khác $O$ thì $HA + HB + HC > HP + HQ + HR = h$ (vì tổng khoảng cách từ một điểm trong tam giác đều đến các cạnh không đổi, bằng chiều cao của tam giác, còn khoảng cách từ một điểm ngoài tam giác đều đến các cạnh lớn hơn chiều cao tam giác đều; bạn đọc tự chứng minh bằng phương pháp diện tích).

## Bài tập tự giải

Cuối cùng, mời các bạn tự giải một số bài tập sau đây:

1. Chứng minh rằng hàm số
   $$y = 7x + \frac{1}{2}\sin 8x + 2\sin 4x + \sin x$$
   luôn luôn đồng biến.
2. Hãy tìm tất cả các giá trị của $m$ để $\dfrac{1}{3}\sin 3x + m\sin 2x + \sin x \ge 0$ khi $0 < x < \pi$.
3. Giải phương trình $(8 - \cos x)(2 + \cos x) = 21 \cdot 5^{|y|}$.
4. Chứng minh rằng, trong mọi tam giác ta đều có
   $$3a^2 + 3b^2 - c^2 \ge 4S\sqrt{3}$$
   trong đó $a, b, c$ là các cạnh, $S$ là diện tích tam giác. Khi nào xảy ra dấu đẳng thức?
5. Trong các tam giác có cùng diện tích, hãy tìm tam giác có tổng bình phương các cạnh bé nhất.
