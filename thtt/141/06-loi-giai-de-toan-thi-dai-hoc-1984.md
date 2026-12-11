---
layout: thtt_article
title: "Lời giải đề toán thi vào các trường Đại học và Cao đẳng năm 1984"
slug: "06-loi-giai-de-toan-thi-dai-hoc-1984"
section: "Thi đại học"
author: "Nguyễn Đình Trí"
issue: 141
month: "1–2"
year: 1985
magazine_pages: "10–12"
lang: vi
permalink: /thtt/141/06-loi-giai-de-toan-thi-dai-hoc-1984/
---

*Xem đề bài tại trang 13, Số 4–1984 Báo Toán học và Tuổi trẻ.*

## Câu I

Phương trình đã cho có nghĩa khi $\cos 2x \ne 0 \iff x \ne (2k + 1)\frac{\pi}{2}$ với $k$ là số nguyên. Với điều kiện ấy, phương trình có thể viết là

$$\sin^6 x + \cos^6 x = m\sin 2x.$$

Nhưng $\sin^6 x + \cos^6 x = 1 - \frac{3}{4}\sin^2 2x$, nên ta được phương trình:

$$3\sin^2 2x + 4m\sin 2x - 4 = 0.$$

Đặt $t = \sin 2x$. Với điều kiện trên ta có $-1 < t < 1$. Vậy ta cần tìm $m$ để phương trình

$$3t^2 + 4mt - 4 = 0 \tag{1}$$

có nghiệm thỏa mãn điều kiện

$$-1 < t < 1. \tag{2}$$

Phương trình $(1)$ luôn có $2$ nghiệm $t_1, t_2$ trái dấu vì tích $t_1 t_2 = -4/3$. Gọi vế trái của phương trình $(1)$ là $f(t)$.

**Cách 1.** Nghiệm của phương trình $(1)$ không thỏa mãn điều kiện $(2)$ khi $t_1 \le -1 < 1 \le t_2$. Vì hệ số đầu của $f(t)$ dương nên điều này xảy ra khi

$$\begin{cases} f(-1) \le 0 \\ f(1) \le 0 \end{cases} \iff \begin{cases} -4m - 1 \le 0 \\ 4m - 1 \le 0 \end{cases} \iff -\frac{1}{4} \le m \le \frac{1}{4}.$$

Vậy phương trình $(1)$ có nghiệm thỏa mãn điều kiện $(2)$, tức là phương trình đã cho có nghiệm, khi $m < -1/4$ hoặc $m > 1/4$. Từ đó ta thấy với $m = -1$ phương trình đã cho có nghiệm (chú ý trong đề gốc hỏi giá trị cụ thể).

**Cách 2.** Nghiệm của phương trình $(1)$ thỏa mãn điều kiện $(2)$ trong các trường hợp sau:

a) $t_1 < -1 < t_2 < 1$ hoặc $-1 < t_1 < 1 < t_2$. Muốn vậy:

$$f(-1)f(1) < 0 \iff -(4m + 1)(4m - 1) < 0 \iff m < -1/4 \text{ hoặc } m > 1/4.$$

b) $-1 < t_1 < t_2 < 1$: điều này không xảy ra vì $t_1 t_2 = -4/3$.

c) $t_1 = -1 < t_2 < 1$: điều này không xảy ra vì nếu $t_1 = -1$ thì $t_2 = 4/3$.

d) $-1 < t_1 < 1 = t_2$: điều này không xảy ra vì nếu $t_2 = 1$ thì $t_1 = -4/3$.

Vậy phương trình $(1)$ có nghiệm thỏa mãn điều kiện $(2)$ nếu $m < -1/4$ hoặc $m > 1/4$. Ta cũng đi đến kết luận như trên.

**Nhận xét:** Tuyệt đại đa số thí sinh làm lần lượt phần 1) và 2) như đề ra. Khi làm phần 1), không ít thí sinh đã không từ điều kiện để phương trình có nghĩa suy ra rằng phương trình vô nghiệm. Thậm chí một số thí sinh đã không tìm điều kiện để phương trình có nghĩa. Khi giải phần 2) khá nhiều thí sinh không biện luận được đầy đủ.

---

## Câu II

Phương trình đầu của hệ có thể viết là $(x - y)(x^2 + xy + y^2 - m) = 0$. Do đó hệ đã cho tương đương với hai hệ sau:

$$\begin{cases} x - y = 0 \\ x + y = -1 \end{cases} \tag{3}$$

và

$$\begin{cases} x^2 + xy + y^2 - m = 0 \\ x + y = -1. \end{cases} \tag{4}$$

Hệ $(3)$ có nghiệm duy nhất $x = y = -1/2$.

Hệ $(4) \Rightarrow \begin{cases} xy = 1 - m \\ x + y = -1. \end{cases}$

Vậy $x, y$ là nghiệm của phương trình bậc hai:

$$X^2 + X + 1 - m = 0. \tag{5}$$

Ta có $\Delta = 4m - 3$. Do đó:

- Nếu $m < 3/4$, phương trình $(5)$ vô nghiệm $\Rightarrow$ hệ $(4)$ vô nghiệm.
- Nếu $m = 3/4$, phương trình $(5)$ có nghiệm kép $X_1 = X_2 = -1/2 \Rightarrow$ hệ $(4)$ có nghiệm kép $x = y = -1/2$.
- Nếu $m > 3/4$, phương trình $(5)$ có hai nghiệm $X_1 = \frac{-1 + \sqrt{4m - 3}}{2}$; $X_2 = \frac{-1 - \sqrt{4m - 3}}{2} \Rightarrow$ hệ $(4)$ có $2$ nghiệm $\begin{cases} x = X_1 \\ y = X_2 \end{cases}$ và $\begin{cases} x = X_2 \\ y = X_1. \end{cases}$

*Tóm lại:*

- Nếu $m < 3/4$, hệ đã cho có $1$ nghiệm $x = y = -1/2$.
- Nếu $m = 3/4$, hệ đã cho có $1$ nghiệm bội ba $x = y = -1/2$.
- Nếu $m > 3/4$, hệ đã cho có $3$ nghiệm phân biệt:

$$\begin{cases} x = -1/2 \\ y = -1/2; \end{cases} \qquad \begin{cases} x = X_1 \\ y = X_2; \end{cases} \qquad \begin{cases} x = X_2 \\ y = X_1. \end{cases}$$

Do đó khi $m = 3$, hệ có $3$ nghiệm:

$$\begin{cases} x = -1/2 \\ y = -1/2; \end{cases} \qquad \begin{cases} x = 1 \\ y = -2; \end{cases} \qquad \begin{cases} x = -2 \\ y = 1. \end{cases}$$

**Nhận xét:** Một số thí sinh không biết phân tích vế trái của phương trình đầu của hệ thành thừa số, mà rút $y$ theo $x$ từ phương trình sau của hệ rồi thay vào phương trình đầu để được một phương trình bậc ba mà cách giải nó không đơn giản chút nào. Một số thí sinh khác lại chỉ suy từ hệ đã cho được một hệ $(4)$ mà thôi, do đó đã bỏ mất một nghiệm.

---

## Câu III

Hàm số $y = 2x^3 - 3(m + 2)x^2 + 6(m + 1)x - 3m + 6$ được xác định với mọi $x$.

$$y' = 6x^2 - 6(m + 2)x + 6(m + 1).$$

$y' = 0$ khi $x = 1$ và $x = m + 1$. Nếu $m \ne 0$ thì $y'$ triệt tiêu và đổi dấu tại hai điểm phân biệt $x = 1$, $x = m + 1$. Vì vậy hàm số đạt cực trị tại hai điểm đó, các cực trị là $y(1) = 8$, $y(m + 1) = 8 - m^3$.

Muốn cho đồ thị của hàm số bậc ba đã cho cắt trục hoành tại ba điểm phân biệt thì hai điểm cực đại và cực tiểu của nó phải ở hai phía đối với trục hoành (xem hình vẽ), tức là:

$$y(1) \cdot y(m + 1) < 0 \iff 8 - m^3 < 0 \iff m > 2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-05-dh84-cau-3.svg' | relative_url }}" alt="Đồ thị hàm bậc ba cắt trục hoành tại 3 điểm phân biệt">
  <figcaption>Hình vẽ minh họa Câu III</figcaption>
</figure>

Vậy đồ thị của hàm số đã cho cắt trục hoành tại ba điểm khác nhau nếu $m > 2$.

**Nhận xét:** Nhiều thí sinh không giải được bài này. Một số thí sinh khi giải bài này đã không nhận xét rằng hàm số chỉ có cực trị khi $m \ne 0$.

---

## Câu IV

**1)** Trong tam giác cân $ABC$ ta có $BC \perp AI$, trong tam giác cân $DBC$ ta có $BC \perp DI$, do đó $BC \perp (ADI)$ nên $BC \perp AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-06-dh84-cau-4-1.svg' | relative_url }}" alt="Hình vẽ tứ diện ABCD và đường vuông góc chung IJ">
  <figcaption>Hình vẽ minh họa Câu IV phần 1 và 2</figcaption>
</figure>

$IJ$ là đường vuông góc chung của $AD$ và $BC$ khi và chỉ khi $IJ \perp AD$. Khi ấy tam giác $IAD$ có $IJ$ là trung tuyến đồng thời là đường cao nên là tam giác cân $IA = ID$. Hai tam giác vuông $AIB, DIB$ có $IB$ chung và $IA = ID$ nên chúng bằng nhau.

Suy ra $AB = DB$ hay $b = c$. Vậy $IJ$ là đường vuông góc chung của $BC$ và $AD$ khi $b = c$. Khi ấy $AD \perp IJ$ và theo trên $AD \perp BJ$ nên $AD \perp (BJC)$, suy ra $AD \perp JC$. Vì $\widehat{CID} = \widehat{CJD} = 90^\circ$ nên hình cầu đường kính $CD$ đi qua $I, J$.

**2)** Vì $BC \perp (ADI)$ nên thể tích phải tìm là $V = \frac{1}{3}\,\text{dt}(ADI) \cdot BC$. Vì $AI \perp BC$, $DI \perp BC$ nên $\widehat{AID} = \alpha$, $\text{dt}(ADI) = \frac{1}{2} IA^2 \sin\alpha$. Trong tam giác vuông $AIB$ ta có $AI = \sqrt{b^2 - a^2/4} \Rightarrow \text{dt}(ADI) = \frac{1}{8}(4b^2 - a^2)\sin\alpha$. Do đó:

$$V = \frac{1}{24}\,a(4b^2 - a^2)\sin\alpha.$$

**3)** Gọi $O$ là điểm giữa của $IJ$, kẻ $OH \perp CD$. Để hình cầu đường kính $IJ$ tiếp xúc với $CD$, ta phải có $OI = OJ = OH$. Khi ấy hai tam giác vuông $OIC$ và $OHC$ bằng nhau vì có cạnh huyền $OC$ chung và $OI = OH$, do đó $CH = CI$. Tương tự, hai tam giác vuông $OJD$ và $OHD$ bằng nhau, nên $DH = DJ$. Vậy $CH + HD = CI + DJ$ hay

$$CI + DJ = CD. \tag{6}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-07-dh84-cau-4-3.svg' | relative_url }}" alt="Hình vẽ Câu IV phần 3: hình cầu đường kính IJ tiếp xúc với CD tại H">
  <figcaption>Hình vẽ minh họa Câu IV phần 3</figcaption>
</figure>

Khi $b = c = a\sqrt{3}/2$ thì $AI = \sqrt{b^2 - a^2/4} = a\sqrt{2}/2$.

Trong tam giác vuông $AIJ$ ta có $AJ = AI \cdot \sin(\alpha/2) = \frac{a\sqrt{2}}{2}\sin(\alpha/2)$.

Thay $CI = a/2$, $DJ = AJ$, $CD = a\sqrt{3}/2$ vào $(6)$, ta được:

$$\frac{a}{2} + \frac{a\sqrt{2}}{2}\sin\frac{\alpha}{2} = \frac{a\sqrt{3}}{2} \Rightarrow \sin\frac{\alpha}{2} = \frac{\sqrt{3} - 1}{\sqrt{2}}.$$

Vì $0 < \frac{\sqrt{3} - 1}{\sqrt{2}} < \frac{1}{\sqrt{2}}$ nên $0 < \alpha/2 < \pi/4$ hay $0 < \alpha < \pi/2$, giá trị chấp nhận được.

**Nhận xét:** Đa số thí sinh chỉ làm được phần 1), chỉ có khá ít thí sinh làm được phần 3).

---

## Câu V

Gọi $O$ là giao điểm của $d, d'$. Lấy trên $d$ hai điểm $P, R$ sao cho $OP = OR = AB$ và lấy trên $d'$ hai điểm $Q, S$ sao cho $OQ = OS = CD$. Giả sử $M$ nằm trong góc (I). Ta có $\text{dt}(MAB) = \text{dt}(MOP)$, $\text{dt}(MCD) = \text{dt}(MOQ) \Rightarrow \text{dt}(MAB) + \text{dt}(MCD) = \text{dt}(MPOQ)$. Vì $\text{dt}(MAB) + \text{dt}(MCD)$ không đổi, giả sử nó bằng $s$, nên $\text{dt}(MPOQ) = s$. Tam giác $OPQ$ cố định nên $\text{dt}(OPQ) = s_0$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-08-dh84-cau-5.svg' | relative_url }}" alt="Hình vẽ minh họa Câu V: quỹ tích là bốn cạnh hình bình hành IJKL">
  <figcaption>Hình vẽ minh họa Câu V</figcaption>
</figure>

Giả sử $s > s_0$. Vì $\text{dt}(MPOQ) = \text{dt}(OPQ) + \text{dt}(MPQ)$ nên $\text{dt}(MPQ) = s - s_0$ không đổi. Vì $P, Q$ cố định và $\text{dt}(MPQ) = s - s_0$, nên $M$ chạy trên đoạn thẳng $IJ$ song song với $PQ$ và cách $PQ$ một khoảng $h = 2(s - s_0)/PQ$. Đảo lại, giả sử $M$ là một điểm bất kỳ trên đoạn $IJ$. Ta có:

$$\text{dt}(MPOQ) = \text{dt}(OPQ) + \text{dt}(MPQ) = s_0 + \frac{1}{2}PQ \cdot h = s_0 + s - s_0 = s.$$

Nhưng $\text{dt}(MAB) = \text{dt}(MOP)$, $\text{dt}(MCD) = \text{dt}(MOQ)$ nên $\text{dt}(MAB) + \text{dt}(MCD) = \text{dt}(MPOQ) = s$. Vậy quỹ tích những điểm $M$ thuộc góc (I) sao cho $\text{dt}(MAB) + \text{dt}(MCD) = s$ là đoạn thẳng $IJ$. Lập luận tương tự cho trường hợp điểm $M$ thuộc các góc (II), (III), (IV), ta thấy rằng quỹ tích phải tìm là bốn cạnh của hình bình hành $IJKL$ có đường chéo nằm trên $d, d'$.

Nếu $s < s_0$ thì quỹ tích phải tìm là bốn cạnh của hình bình hành $IJKL$ nằm trong hình $PQRS$, còn nếu $s = s_0$ thì quỹ tích chính là bốn cạnh của hình bình hành $PQRS$.
