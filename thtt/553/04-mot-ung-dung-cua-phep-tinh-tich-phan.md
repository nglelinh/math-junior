---
layout: thtt_article
title: "Một ứng dụng của phép tính tích phân"
slug: "04-mot-ung-dung-cua-phep-tinh-tich-phan"
section: "Diễn đàn dạy học toán"
author: "Phan Thế Hải (GV CĐSP Bà Rịa - Vũng Tàu)"
issue: 553
month: 7
year: 2023
magazine_pages: "10–15"
lang: vi
permalink: /thtt/553/04-mot-ung-dung-cua-phep-tinh-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong cuộc sống hằng ngày, ai ai trong chúng ta cũng đều phải uống nước. Thường thì nước sẽ được uống bằng ly (hay còn gọi là cốc). Có người sẽ uống hết ly nhưng cũng có người uống được một phần nước trong ly rồi dừng lại. Chẳng hạn, có một chiếc ly hình trụ chứa đầy nước, ta sẽ uống đi một phần nước và phần còn lại được thể hiện như trong hình 1 và hình 2 dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h1.svg' | relative_url }}" alt="Hình 1 — Ly hình trụ nghiêng, nước phủ trọn mặt đáy">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h2.svg' | relative_url }}" alt="Hình 2 — Ly hình trụ nghiêng, nước chỉ phủ một phần mặt đáy">
  <figcaption>Hình 2</figcaption>
</figure>

Một câu hỏi tự nhiên được đặt ra ở đây là: Lượng nước còn lại trong các ly là bao nhiêu?

Đối với hình 1, vì nước còn lại trong ly vừa phủ trọn mặt đáy nên chúng ta dễ dàng suy ra được phần nước này bằng $\frac{1}{2}$ thể tích của ly. Tuy nhiên, đối với phần nước trong ly như ở hình 2 thì việc đưa ra một con số chính xác là không dễ dàng, để tính được chính xác thể tích của nó, chúng ta cần phải dùng đến phép tính tích phân.

Trong bài viết này, chúng tôi sẽ đề cập về ứng dụng của phép tính tích phân để tính thể tích của nước trong một chiếc ly hình trụ khi chúng ta nghiêng chiếc ly ở các góc nghiêng khác nhau. Kết quả này nhằm đóng góp một phần nhỏ bé được thể hiện trong quan điểm khi xây dựng chương trình môn toán đối với Chương trình giáo dục phổ thông 2018, đó là: *Chương trình môn toán chú trọng tính ứng dụng, gắn kết với thực tiễn hay các môn học, hoạt động giáo dục khác, đặc biệt với các môn học nhằm thực hiện giáo dục STEM, gắn với xu hướng phát triển hiện đại của kinh tế, khoa học, đời sống xã hội và những vấn đề cấp thiết có tính toàn cầu, ...*

### 1. Nội dung

#### 1.1. Công thức tính thể tích của một vật thể

Giả sử chúng ta cắt một vật thể $T$ bởi hai mặt phẳng $(P)$ và $(Q)$ vuông góc với trục $Ox$ lần lượt tại $x = a$, $x = b$ ($a < b$). Một mặt phẳng tùy ý vuông góc với $Ox$ tại điểm $x$ ($a \le x \le b$) cắt $T$ theo thiết diện có diện tích là $S(x)$ (xem hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h3.svg' | relative_url }}" alt="Hình 3 — Vật thể T với thiết diện S(x) vuông góc trục Ox">
  <figcaption>Hình 3</figcaption>
</figure>

Giả sử $S(x)$ là một hàm số liên tục trên đoạn $[a, b]$, khi đó thể tích $V$ của phần vật thể $T$ giới hạn bởi hai mặt phẳng $(P)$ và $(Q)$ được tính theo công thức:
$$V = \int_a^b S(x)\,dx.$$

#### 1.2. Tính thể tích còn lại của nước trong ly

Trong phần tiếp theo sau đây, chiếc ly được xem xét là chiếc ly thủy tinh hình trụ có bán kính đáy $r$, chiều cao $L$ và tâm đáy là $C$. Giả sử chiếc ly được đổ đầy nước. Khi đó, thể tích của nước trong ly là $V_0 = \pi r^2 L$. Bây giờ, chúng ta sẽ đổ bớt nước ra ngoài trong các trường hợp cụ thể như sau:

**Trường hợp 1.** *Chúng ta sẽ nghiêng chiếc ly sao cho phần nước còn lại trong ly có giao tuyến tạo bởi mặt nước và thành ly (không phải đáy ly) cách chu vi đáy ở chỗ ngắn nhất một khoảng là $h$. Khi đó, thể tích nước trong ly còn lại là bao nhiêu so với $V_0$?*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h4.svg' | relative_url }}" alt="Hình 4 — Thiết diện hình thang vuông STUV trong Trường hợp 1">
  <figcaption>Hình 4</figcaption>
</figure>

Trước hết chúng ta chọn trục tọa độ $Cx$ (xem hình 4). Mặt phẳng $PQBA$ là mặt phẳng vuông góc với trục $Cx$ và đi qua tâm $C$. Bây giờ ta cắt khối nước theo một thiết diện vuông góc với trục $Cx$ và đi qua điểm có hoành độ $x$, khi đó thiết diện là hình thang vuông $STUV$ có chiều cao là $SV$. Nếu $S(x)$ là diện tích của hình thang $STUV$ thì thể tích của khối nước sẽ là $V = \int_{-r}^r S(x)\,dx$. Để tính diện tích hình thang $STUV$, ta chiếu vuông góc hình thang này lên mặt phẳng chứa hình thang vuông $PQBA$. Gọi hình chiếu của hình thang $STUV$ là hình thang $S'T'U'V'$ (xem hình 5). Khi đó, ta có $PQ = h$, $AB = L$, $PA = 2r$, $S'V' = SV = 2\sqrt{r^2 - x^2}$, do đó:
$$PS' = V'A = \frac{1}{2}(PA - S'V') = \frac{1}{2}\left(2r - 2\sqrt{r^2 - x^2}\right) = r - \sqrt{r^2 - x^2}$$
và
$$PV' = PA - V'A = 2r - \left(r - \sqrt{r^2 - x^2}\right) = r + \sqrt{r^2 - x^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h5.svg' | relative_url }}" alt="Hình 5 — Hình chiếu S'T'U'V' trên mặt phẳng PQBA">
  <figcaption>Hình 5</figcaption>
</figure>

Lúc này ta có:
$$\frac{PS'}{PA} = \frac{r - \sqrt{r^2 - x^2}}{2r} \quad \text{và} \quad \frac{PV'}{PA} = \frac{r + \sqrt{r^2 - x^2}}{2r}.$$

Xét hình thang $PQBA$ thì chúng ta dễ dàng chứng minh được:
$$ST = S'T' = h + (L - h)\frac{PS'}{PA} = h + (L - h)\frac{r - \sqrt{r^2 - x^2}}{2r}$$
và
$$VU = V'U' = h + (L - h)\frac{PV'}{PA} = h + (L - h)\frac{r + \sqrt{r^2 - x^2}}{2r}.$$

Do đó:
$$\begin{aligned}
S(x) &= \frac{1}{2}\cdot SV \cdot (ST + VU) \\
&= \frac{1}{2}\cdot 2\sqrt{r^2 - x^2}\left(h + (L-h)\frac{r - \sqrt{r^2 - x^2}}{2r} + h + (L-h)\frac{r + \sqrt{r^2 - x^2}}{2r}\right) \\
&= (L + h)\sqrt{r^2 - x^2}.
\end{aligned}$$

Vậy:
$$\begin{aligned}
V &= \int_{-r}^{r} (L + h)\sqrt{r^2 - x^2}\,dx \\
&= (L + h)\left[\frac{x\sqrt{r^2 - x^2}}{2} + \frac{r^2}{2}\arcsin\frac{x}{r}\right]_{-r}^{r} \\
&= \frac{\pi r^2 (L + h)}{2} = \frac{1}{2}V_0 + \frac{\pi r^2 h}{2}.
\end{aligned}$$

**Nhận xét.**
- Khi $h = 0$ thì $V = \frac{1}{2}V_0 + \frac{\pi r^2 \cdot 0}{2} = \frac{1}{2}V_0$. Đây chính là trường hợp nước trong ly như Hình 1 đã được đề cập ở phần đầu của bài viết này.
- Khi $h = \frac{L}{3}$ thì $V = \frac{1}{2}V_0 + \frac{\pi r^2 h}{2} = \frac{1}{2}V_0 + \frac{\pi r^2 L}{6} = \frac{1}{2}V_0 + \frac{1}{6}V_0 = \frac{2}{3}V_0$. Đây là một kết quả bất ngờ và rất thú vị vì khi ta nghiêng ly sao cho $h$ bằng $\frac{1}{3}$ chiều cao của ly, lúc đó lượng nước bị đổ ra ngoài đúng bằng $\frac{1}{3}$ thể tích của ly.
- Khi $h = L$ thì $V = \frac{1}{2}V_0 + \frac{\pi r^2 L}{2} = V_0$. Đây chính là lúc nước đang đầy ly.
- Trong lời giải nêu trên, chúng ta đã dùng một công cụ mạnh để giải quyết bài toán, đó là phép tính tích phân. Thực ra, trong trường hợp này, chúng ta có thể tính toán đơn giản hơn như sau. Chúng ta sẽ chia hình trụ thành 2 phần. Phần 1 là hình trụ có chiều cao bằng $h$ tính từ đáy lên. Phần 2 là phần hình trụ còn lại. Đối với phần 1 thì thể tích của nước sẽ là $V_1 = \pi r^2 h$ (do phần này chứa đầy nước). Đối với phần 2 thì do nó có chiều cao là $L - h$ và nước chiếm một nửa nên thể tích nước sẽ là $V_2 = \frac{1}{2}\pi r^2 (L - h)$. Như vậy, thể tích nước còn lại trong trường hợp 1 sẽ là:
$$V = V_1 + V_2 = \pi r^2 h + \frac{1}{2}\pi r^2(L - h) = \frac{\pi r^2 (L + h)}{2}.$$

**Trường hợp 2.** *Chúng ta sẽ nghiêng chiếc ly sao cho phần nước còn lại trong ly có giao tuyến tạo bởi mặt nước và đáy ly cách tâm $C$ một khoảng là $h$ về phía trên. Khi đó, thể tích nước trong ly còn lại là bao nhiêu so với $V_0$?*

**Lời giải.** Vẽ trục $Cx$ song song với mặt nước khi nghiêng. Bây giờ ta cắt khối nước theo một thiết diện vuông góc với trục $Cx$ và đi qua điểm có hoành độ $x$ thì trong trường hợp này, vấn đề trở nên phức tạp hơn. Cụ thể là, trong đoạn $\left[-\sqrt{r^2 - h^2}; \sqrt{r^2 - h^2}\right]$ trên trục $Cx$ thì thiết diện là hình tam giác nhưng tại các đoạn $\left[-r; -\sqrt{r^2 - h^2}\right]$ và $\left[\sqrt{r^2 - h^2}; r\right]$ trên trục $Cx$ thì thiết diện lại là hình thang.

+ Trước hết, ta cần tính toán trong trường hợp thiết diện là hình tam giác, tức $x \in \left[-\sqrt{r^2 - h^2}; \sqrt{r^2 - h^2}\right]$.

Cũng lý luận như trường hợp 1, chúng ta chọn trục tọa độ $Cx$ và một số thông tin khác như trong hình 6 dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h6.svg' | relative_url }}" alt="Hình 6 — Thiết diện tam giác vuông DEF trong Trường hợp 2">
  <figcaption>Hình 6</figcaption>
</figure>

Bây giờ ta cắt khối nước theo một thiết diện vuông góc với trục $Cx$ và đi qua điểm có hoành độ $x$, khi đó thiết diện là tam giác vuông $DEF$ (vuông tại $E$). Chiếu vuông góc tam giác này lên mặt phẳng vuông góc với trục $Cx$ và đi qua tâm $C$. Khi đó, các cạnh của tam giác $DEF$ có quan hệ với $L, r$ và $h$ được thể hiện như trong hình 7.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h7.svg' | relative_url }}" alt="Hình 7 — Quan hệ cạnh tam giác DEF với L và r+h">
  <figcaption>Hình 7</figcaption>
</figure>

Vì $\frac{DE}{r+h} = \frac{EF}{L}$ nên $EF = \frac{L}{r+h}DE$.

Do $DE = \sqrt{r^2 - x^2} + h$ nên ta có diện tích của tam giác $DEF$ là:
$$S(x) = \frac{1}{2}\cdot DE \cdot EF = \frac{L}{2(r+h)}\cdot DE^2 = \frac{L}{2(r+h)}\left[(r^2 - x^2) + h^2 + 2h\sqrt{r^2 - x^2}\right].$$

Vậy $V_1$ là:
$$V_1 = \int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} S(x)\,dx = \frac{L}{2(r+h)}\left[\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} (r^2 - x^2)\,dx + h^2\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} dx + 2h\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} \sqrt{r^2 - x^2}\,dx\right].$$

Ta có:
- $\displaystyle \int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} (r^2 - x^2)\,dx = 2\int_0^{\sqrt{r^2 - h^2}} (r^2 - x^2)\,dx = 2\left[r^2 x - \frac{x^3}{3}\right]_0^{\sqrt{r^2 - h^2}} = 2\left[r^2\sqrt{r^2 - h^2} - \frac{(r^2 - h^2)\sqrt{r^2 - h^2}}{3}\right] = 2\cdot\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3}$.
- $\displaystyle h^2\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} dx = \left[h^2 x\right]_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} = 2h^2\sqrt{r^2 - h^2}$.
- $\displaystyle 2h\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} \sqrt{r^2 - x^2}\,dx = 2h\left[\frac{x\sqrt{r^2 - x^2}}{2} + \frac{r^2}{2}\arcsin\frac{x}{r}\right]_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}}$
$$\begin{aligned}
&= 2h\left[\left(\frac{h\sqrt{r^2 - h^2}}{2} + \frac{r^2}{2}\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right) - \left(\frac{-h\sqrt{r^2 - h^2}}{2} + \frac{r^2}{2}\arcsin\frac{-\sqrt{r^2 - h^2}}{r}\right)\right] \\
&= 2h\left(h\sqrt{r^2 - h^2} + r^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right).
\end{aligned}$$

Do đó:
$$\begin{aligned}
V_1 &= \frac{L}{2(r+h)}\left\{2\left[\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3}\right] + 2h^2\sqrt{r^2 - h^2} + 2h\left(h\sqrt{r^2 - h^2} + r^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right)\right\} \\
&= \frac{L}{r+h}\left[\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3} + 2h^2\sqrt{r^2 - h^2} + hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right] \\
&= \frac{L}{r+h}\left[\frac{2r^2\sqrt{r^2 - h^2} + 7h^2\sqrt{r^2 - h^2}}{3} + hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right].
\end{aligned}$$

+ Tiếp theo, chúng ta cần tính toán trong trường hợp thiết diện là hình thang, tức là $x$ thuộc các đoạn $\left[-r; -\sqrt{r^2 - h^2}\right]$ và $\left[\sqrt{r^2 - h^2}; r\right]$.

Cũng lý luận như trên, chúng ta chọn trục tọa độ $Cx$ và một số thông tin khác như trong hình 8 dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h8.svg' | relative_url }}" alt="Hình 8 — Thiết diện hình thang vuông STUV trong Trường hợp 2">
  <figcaption>Hình 8</figcaption>
</figure>

Mặt phẳng $PAB$ là mặt phẳng vuông góc với trục $Cx$ và đi qua tâm $C$. Khi chúng ta cắt khối nước theo một thiết diện vuông góc với trục $Cx$ và đi qua điểm có hoành độ $x$ mà $x$ thuộc các đoạn $\left[-r; -\sqrt{r^2 - h^2}\right]$ và $\left[\sqrt{r^2 - h^2}; r\right]$ thì thiết diện là hình thang vuông $STUV$ có chiều cao là $SV$. Giả sử hình chiếu vuông góc của hình thang $STUV$ lên mặt phẳng $PAB$ là hình thang $S'T'U'V'$ (xem hình 9). Khi đó, xét hai tam giác đồng dạng là $\triangle PS'T'$ và $\triangle PAB$ ta có: $\frac{PS'}{PA} = \frac{S'T'}{AB}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h9.svg' | relative_url }}" alt="Hình 9 — Hình chiếu S'T'U'V' trong tam giác PAB">
  <figcaption>Hình 9</figcaption>
</figure>

$$\Rightarrow ST = S'T' = \frac{AB \cdot PS'}{PA} = \frac{L\left(h - \sqrt{r^2 - x^2}\right)}{r+h}.$$

Một cách tương tự, ta có $\frac{PV'}{PA} = \frac{V'U'}{AB}$:
$$\Rightarrow VU = V'U' = \frac{AB(PA - V'A)}{PA} = \frac{L\left((r+h) - r + \sqrt{r^2 - x^2}\right)}{r+h} = \frac{L\left(h + \sqrt{r^2 - x^2}\right)}{r+h}.$$

Do đó:
$$S(x) = \frac{1}{2}\cdot SV \cdot (ST + VU) = \frac{1}{2}\cdot 2\sqrt{r^2 - x^2}\left(\frac{L\left(h - \sqrt{r^2 - x^2}\right)}{r+h} + \frac{L\left(h + \sqrt{r^2 - x^2}\right)}{r+h}\right) = \frac{2hL\sqrt{r^2 - x^2}}{r+h}.$$

Vậy:
$$\begin{aligned}
V_2 &= 2\int_{\sqrt{r^2 - h^2}}^{r} \frac{2hL\sqrt{r^2 - x^2}}{r+h}\,dx = \frac{4hL}{r+h}\int_{\sqrt{r^2 - h^2}}^{r} \sqrt{r^2 - x^2}\,dx \\
&= \frac{4hL}{r+h}\left[\frac{x\sqrt{r^2 - x^2}}{2} + \frac{r^2}{2}\arcsin\frac{x}{r}\right]_{\sqrt{r^2 - h^2}}^{r} \\
&= \frac{4hL}{r+h}\left(\frac{\pi r^2}{4} - \frac{h\sqrt{r^2 - h^2}}{2} - \frac{r^2}{2}\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right) \\
&= \frac{L}{r+h}\left(h\pi r^2 - 2h^2\sqrt{r^2 - h^2} - 2hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right).
\end{aligned}$$

Tóm lại, thể tích của khối nước trong trường hợp 2 này là:
$$\begin{aligned}
V = V_1 + V_2 &= \frac{L}{r+h}\left[\left(\frac{2r^2\sqrt{r^2 - h^2} + 7h^2\sqrt{r^2 - h^2}}{3} + hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right)\right. \\
&\qquad \left.+ \left(h\pi r^2 - 2h^2\sqrt{r^2 - h^2} - 2hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right)\right] \\
&= \frac{L}{r+h}\left[\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3} + h\pi r^2 - hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right] \\
&= \frac{L}{r+h}\left[\sqrt{r^2 - h^2}\cdot\frac{2r^2 + h^2}{3} + hr^2\left(\pi - \arcsin\frac{\sqrt{r^2 - h^2}}{r}\right)\right].
\end{aligned}$$

**Nhận xét.**
- Khi $h = 0$ thì $V = \frac{2r^2 L}{3} = \frac{2}{3\pi}V_0 \approx 0{,}21\,V_0$. Đây chính là trường hợp nước trong ly như Hình 2 đã được đề cập ở phần đầu của bài viết này.
- Khi $h = r$ thì $V = \frac{\pi r^2 L}{2} = \frac{1}{2}V_0$. Đây chính là trường hợp nước trong ly như Hình 1 đã được đề cập ở phần đầu của bài viết và cũng đã được bình luận trong trường hợp 1 khi $h = 0$.

**Trường hợp 3.** *Chúng ta sẽ nghiêng chiếc ly sao cho phần nước còn lại trong ly có giao tuyến tạo bởi mặt nước và đáy ly cách tâm $C$ một khoảng là $h$ về phía dưới (với điều kiện là $h \neq r$). Khi đó, thể tích nước trong ly còn lại là bao nhiêu so với $V_0$?*

**Lời giải.** Chúng ta chọn trục tọa độ $Cx$ và một số thông tin khác như trong hình 10 dưới đây.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h10.svg' | relative_url }}" alt="Hình 10 — Thiết diện tam giác vuông DEF trong Trường hợp 3">
  <figcaption>Hình 10</figcaption>
</figure>

Bây giờ ta cắt khối nước theo một thiết diện vuông góc với trục $Cx$ và đi qua điểm có hoành độ $x$, khi đó thiết diện là tam giác vuông $DEF$ (vuông tại $E$). Chiếu vuông góc tam giác này lên mặt phẳng vuông góc với trục $Cx$ và đi qua tâm $C$. Khi đó, các cạnh của tam giác $DEF$ có quan hệ với $L, r$ và $h$ được thể hiện như trong hình 11.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-04-h11.svg' | relative_url }}" alt="Hình 11 — Quan hệ cạnh tam giác DEF với L và r-h">
  <figcaption>Hình 11</figcaption>
</figure>

Vì $\frac{DE}{r-h} = \frac{EF}{L}$ nên $EF = \frac{L}{r-h}DE$.

Do $DE = \sqrt{r^2 - x^2} - h$ nên ta có diện tích của tam giác $DEF$ là:
$$S(x) = \frac{1}{2}\cdot DE \cdot EF = \frac{L}{2(r-h)}\cdot DE^2 = \frac{L}{2(r-h)}\left[(r^2 - x^2) + h^2 - 2h\sqrt{r^2 - x^2}\right].$$

Vậy:
$$V = \frac{L}{2(r-h)}\left[\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} (r^2 - x^2)\,dx + h^2\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} dx - 2h\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} \sqrt{r^2 - x^2}\,dx\right].$$

Ta có:
- $\displaystyle \int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} (r^2 - x^2)\,dx = 2\int_0^{\sqrt{r^2 - h^2}} (r^2 - x^2)\,dx = 2\left[r^2 x - \frac{x^3}{3}\right]_0^{\sqrt{r^2 - h^2}} = 2\left[r^2\sqrt{r^2 - h^2} - \frac{(r^2 - h^2)\sqrt{r^2 - h^2}}{3}\right] = 2\cdot\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3}$.
- $\displaystyle h^2\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} dx = \left[h^2 x\right]_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} = 2h^2\sqrt{r^2 - h^2}$.
- $\displaystyle -2h\int_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} \sqrt{r^2 - x^2}\,dx = -2h\left[\frac{x\sqrt{r^2 - x^2}}{2} + \frac{r^2}{2}\arcsin\frac{x}{r}\right]_{-\sqrt{r^2 - h^2}}^{\sqrt{r^2 - h^2}} = -2h\left(h\sqrt{r^2 - h^2} + r^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right)$.

Do đó:
$$\begin{aligned}
V &= \frac{L}{2(r-h)}\left[2\cdot\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3} + 2h^2\sqrt{r^2 - h^2} - 2h\left(h\sqrt{r^2 - h^2} + r^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right)\right] \\
&= \frac{L}{r-h}\left[\frac{2r^2\sqrt{r^2 - h^2} + h^2\sqrt{r^2 - h^2}}{3} - hr^2\arcsin\frac{\sqrt{r^2 - h^2}}{r}\right].
\end{aligned}$$

**Nhận xét.** Khi $h = 0$ thì $V = \frac{L}{r}\cdot\frac{2r^3}{3} = \frac{2r^2 L}{3} = \frac{2}{3\pi}V_0 \approx 0{,}21\,V_0$. Đây chính là trường hợp nước trong ly như Hình 2 đã được đề cập ở phần đầu của bài viết này và cũng đã được bình luận trong trường hợp 2 khi $h = 0$.

### 2. Kết luận

Qua các kết quả nêu trên, chúng ta thấy việc ứng dụng tích phân để nghiên cứu các bài toán thực tiễn là rất quan trọng và có ý nghĩa. Những nội dung nêu trên mới chỉ dừng lại ở việc dùng phép tính tích phân để tính thể tích còn lại của nước khi chúng ta nghiêng một chiếc ly hình trụ ở các góc nghiêng khác nhau. Chúng tôi hy vọng rằng, những nội dung trong bài viết sẽ là những gợi ý để độc giả có thể đồng hành cùng chúng tôi trong việc đưa toán học vào thực tiễn nhằm góp phần cải tạo thế giới này ngày một tốt hơn.
