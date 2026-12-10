---
layout: thtt_article
title: "Làm quen một chút với liên phân số"
slug: "01-lien-phan-so"
section: "Kiến thức cơ sở"
author: "Hoàng Chúng"
issue: 104
month: 10
year: 1978
magazine_pages: "1–3"
lang: vi
permalink: /thtt/104/01-lien-phan-so/
---

**1.** Ở lớp đầu cấp III, bạn đã học về căn số và biết rằng căn bậc hai của các số không chính phương là số vô tỉ và có thể biểu diễn bằng một *số thập phân vô hạn không tuần hoàn*. Tất nhiên, đối với số thập phân vô hạn không tuần hoàn ta chỉ có thể biết được một số chữ số thập phân của nó mà thôi. Thí dụ:

$$\sqrt{2} = 1{,}41421\dots \qquad \pi = 3{,}141592\dots$$

Bạn chắc có lúc tự đặt vấn đề: làm thế nào để tìm các chữ số thập phân đó với số lượng mà ta muốn, nói cách khác: làm thế nào tìm một phân số hay một số thập phân hữu hạn biểu diễn gần đúng số vô tỉ đó, với độ chính xác cho trước?

**2.** Trường hợp đơn giản nhất là với các căn bậc hai của các số, người ta đã tìm ra một thuật toán để giải quyết vấn đề trên (thuật toán khai phương các số). Tuy nhiên nhiều bạn có thể không biết thuật toán này, một số bạn khác có thể biết, nhưng không hiểu cơ sở lý luận của thuật toán và vì không dùng thường xuyên nên có thể không còn nhớ.

Bây giờ, nếu có người nhờ bạn: «viết giúp $\sqrt{3}$ gần đúng dưới dạng một phân số thường hay một số thập phân, với sai số không quá $1/10^5$», bạn có thể sử dụng kiến thức của lớp đầu cấp III thôi để trả lời được không?

Sau đây là một cách rất đơn giản giúp bạn trả lời câu hỏi đó.

Chú ý rằng

$$1 < \sqrt{3} < 2 \tag{1}$$

ta có thể đặt:

$$\sqrt{3} = 1 + \frac{1}{a_1} \quad (a_1 > 1)$$

do đó

$$a_1 = \frac{1}{\sqrt{3} - 1} = \frac{\sqrt{3} + 1}{2}.$$

Do $(1)$, nên có thể đặt:

$$a_1 = \frac{\sqrt{3} + 1}{2} = 1 + \frac{1}{a_2} \quad (a_2 > 1)$$

hay là

$$a_2 = \frac{2}{\sqrt{3} - 1} = \sqrt{3} + 1.$$

Do $(1)$, nên có thể đặt:

$$a_2 = \sqrt{3} + 1 = 2 + \frac{1}{a_3} \quad (a_3 > 1)$$

hay là

$$a_3 = \frac{1}{\sqrt{3} - 1} = \frac{\sqrt{3} + 1}{2}.$$

Ta thấy $a_3 = a_1$, do đó có thể viết $a_3 = 1 + 1/a_4$ (với $a_4 = a_2$), $a_4 = 2 + 1/a_5$ (với $a_5 = a_3$), v.v...

Tóm lại ta có:

$$\begin{aligned}
\sqrt{3} &= 1 + 1/a_1 \\
a_1 &= 1 + 1/a_2 \\
a_2 &= 2 + 1/a_3 \\
a_3 &= 1 + 1/a_4 \\
a_4 &= 2 + 1/a_5 \\
a_5 &= 1 + 1/a_6 \\
&\;\;\dots
\end{aligned}$$

trong đó tất cả các $a_i$ đều là các số dương lớn hơn $1$ *(chú thích số hóa: bản in gốc ghi nhầm là «số nguyên dương»)*.

Từ các kết quả trên đây, ta có thể tìm phân số biểu diễn gần đúng $\sqrt{3}$ với độ chính xác ngày càng cao. Chẳng hạn nếu ta lấy $a_1 \approx 1$ thì $\sqrt{3} \approx 1 + 1/1 = 2$.

Nếu lấy $a_2 \approx 2$ thì

$$\sqrt{3} \approx 1 + \cfrac{1}{1 + \cfrac{1}{2}} = \frac{5}{3}.$$

Nếu lấy $a_3 \approx 1$ thì

$$\sqrt{3} \approx 1 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1}}} = \frac{7}{4}$$

*(tính từ dưới lên: $2 + \frac{1}{1} = 3$, $1 + \frac{1}{3} = \frac{4}{3}$, $1 + \frac{3}{4} = \frac{7}{4}$)*.

Nếu lấy $a_4 \approx 2$ thì được

$$\sqrt{3} \approx 1 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1 + \cfrac{1}{2}}}} = \frac{19}{11}.$$

Nếu lấy $a_5 \approx 1$ thì được

$$\sqrt{3} \approx 1 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1}}}}} = \frac{26}{15}.$$

Các bạn có thể thấy rằng các phân số trên đây cho giá trị ngày càng chính xác của $\sqrt{3}$:

$$2,\quad \frac{5}{3},\quad \frac{7}{4},\quad \frac{19}{11},\quad \frac{26}{15},\quad \dots$$

Thực vậy, bình phương các số đó ta có các giá trị gần đúng bằng $3$, với sai số ngày càng bé:

$$\begin{aligned}
2^2 &= 4, \qquad \left(\frac{5}{3}\right)^2 = \frac{25}{9} = 2{,}77\dots \\
\left(\frac{7}{4}\right)^2 &= \frac{49}{16} = 3{,}06\dots \\
\left(\frac{19}{11}\right)^2 &= \frac{361}{121} = 2{,}98\dots \\
\left(\frac{26}{15}\right)^2 &= \frac{676}{225} = 3{,}004\dots
\end{aligned}$$

**3.** Các biểu thức như

$$1 + \cfrac{1}{1 + \cfrac{1}{2}}, \qquad 1 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1}}}, \quad \dots$$

được gọi là các *liên phân số*. Một cách tổng quát, liên phân số bậc $k$ là biểu thức dạng

$$a_0 + \cfrac{1}{a_1 + \cfrac{1}{a_2 + \cfrac{1}{\ddots + \cfrac{1}{a_k}}}}$$

trong đó $a_0$ là *nguyên*, còn $a_1, a_2, \dots, a_k$ là *số nguyên dương*. Liên phân số bậc $k$ được ký hiệu gọn là

$$[a_0, a_1, a_2, \dots, a_k].$$

Qua các thí dụ ở trên, ta đã thấy có thể đổi một liên phân số thành một phân số thường. Người ta chứng minh rằng ngược lại, mỗi số hữu tỉ đều có thể biểu diễn duy nhất dưới dạng một liên phân số bậc $k$ nào đó. Thí dụ:

$$\frac{37}{7} = 5 + \frac{2}{7} = 5 + \cfrac{1}{\cfrac{7}{2}} = 5 + \cfrac{1}{3 + \cfrac{1}{2}} = [5, 3, 2].$$

$$\frac{256}{117} = 2 + \frac{22}{117} = 2 + \cfrac{1}{\cfrac{117}{22}} = 2 + \cfrac{1}{5 + \cfrac{7}{22}} = 2 + \cfrac{1}{5 + \cfrac{1}{\cfrac{22}{7}}} = 2 + \cfrac{1}{5 + \cfrac{1}{3 + \cfrac{1}{7}}} = [2, 5, 3, 7].$$

$$-\frac{37}{7} = -6 + \frac{5}{7} = -6 + \cfrac{1}{\cfrac{7}{5}} = -6 + \cfrac{1}{1 + \cfrac{2}{5}} \qquad \text{(chú thích: bản in gốc tính } -\frac{37}{7} = -6 + \frac{6}{7} = [-6, 1, 6]\text{, tức phân số } -\frac{36}{7}\text{)}.$$

**4.** Nếu ta kéo dài mãi cách tìm căn bậc hai của $\sqrt{3}$ như đã làm ở trên thì ta đi đến một *liên phân số vô hạn*:

$$1 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{1 + \cdots}}}}} = [1, 1, 2, 1, 2, 1, \dots].$$

Người ta đã chứng minh rằng mỗi liên phân số vô hạn biểu diễn một số vô tỉ, và ngược lại mỗi số vô tỉ được biểu diễn bởi một liên phân số vô hạn.

Liên phân số vô hạn biểu diễn $\sqrt{3}$ là một liên phân số vô hạn *tuần hoàn*, chu kỳ là $(1, 2)$. Ta viết:

$$\sqrt{3} = [1, \overline{1, 2}].$$

Các bạn dễ dàng tìm thấy rằng:

$$\sqrt{2} = [1, \overline{2}], \qquad \sqrt{5} = [2, \overline{4}], \qquad \sqrt{6} = [2, \overline{2, 4}].$$

Nhưng không phải bao giờ ta cũng có kết quả «đẹp» như vậy. Từ giữa thế kỷ XVIII, nhà toán học vĩ đại Ơ-le đã chứng minh rằng mọi số vô tỉ dạng $(a + b\sqrt{c})/d$ ($a, b, c, d$ nguyên và $b, c, d \neq 0$) có thể viết dưới dạng liên phân số vô hạn tuần hoàn, và ngược lại mỗi liên phân số vô hạn tuần hoàn biểu diễn một số vô tỉ có dạng $(a + b\sqrt{c})/d$. Như vậy, liên phân số giúp ta thấy một nét bản chất của các số vô tỉ dạng này. Nói riêng, liên phân số vô hạn tuần hoàn

$$1 + \cfrac{1}{1 + \cfrac{1}{1 + \cfrac{1}{1 + \cdots}}} = [1, \overline{1}]$$

biểu diễn số $\varphi = (1 + \sqrt{5})/2$. Số $\varphi$ xuất hiện trong «phép chia vàng»; phép chia một đoạn thẳng thành hai phần $x, y$ được gọi là một «phép chia vàng» (tức là một phép chia rất đẹp), nếu như

$$\frac{x + y}{x} = \frac{x}{y}.$$

Lấy $y = 1$ thì $\dfrac{x + 1}{x} = \dfrac{x}{1}$ hay $x^2 - x - 1 = 0$.

Nghiệm dương của phương trình này chính là số $\varphi$. Từ thời thượng cổ, người ta đã thấy rằng một hình chữ nhật (hình dạng quyển sách, mặt bàn, khung cửa...) có hai cạnh tỉ lệ với $x, y$ như trên thì được nhiều người ưa thích nhất, trông đẹp mắt nhất, do đó «phép chia vàng» được sử dụng rộng rãi trong đời sống.

Đối với số $e$ (cơ số của lô-ga-rit tự nhiên), người ta tìm thấy rằng

$$e = [2, 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, 1, 1, 10, 1, 1, \dots].$$

Liên phân số vô hạn này không tuần hoàn, nhưng cũng được lập theo một quy luật: $1, 2$, hai lần $1$, $4$, hai lần $1$, $6$, hai lần $1$, $8$... Đối với số $\pi$, người ta chưa tìm thấy một quy luật gì trong biểu diễn nó bằng liên phân số:

$$\pi = [3, 7, 15, 1, 292, 1, 1, \dots] \quad \text{(bản in gốc ghi } [3, 7, 15, 1, 292, 11, \dots]\text{)}.$$

**5.** Liên phân số là một công cụ có hiệu lực trong nhiều vấn đề toán học. Nói riêng, nó giúp biểu diễn xấp xỉ các số thực rất tiện lợi.

Cho số thực $\alpha$ biểu diễn bởi liên phân số

$$d = [a_0, a_1, a_2, \dots].$$

Xét liên phân số

$$d_n = [a_0, a_1, \dots, a_n].$$

Sau khi thực hiện các phép tính trong $d_n$ (từ dưới lên), ta được một phân số $P_n/Q_n$. Ta gọi $d_n = P_n/Q_n$ là *giản phân bậc $n$* của $d$ (nếu $d$ có bậc là $k$ thì $n \le k$).

Trong thí dụ trên đây về tìm giá trị của $\sqrt{3}$:

$$\sqrt{3} = [1, 1, 2, 1, 2, 1, 2, 1, \dots],$$

ta đã tính các giản phân

$$d_1 = [1, 1] = \frac{2}{1}, \quad d_2 = [1, 1, 2] = \frac{5}{3}, \quad d_3 = [1, 1, 2, 1] = \frac{7}{4}, \quad d_4 = [1, 1, 2, 1, 2] = \frac{19}{11}, \dots$$

Gọi $d_n = P_n/Q_n$ và $d_{n+1} = P_{n+1}/Q_{n+1}$ là các giản phân bậc $n$ và bậc $n+1$ của liên phân số $d$ biểu diễn số $\alpha$. Người ta chứng minh được rằng nếu dùng $P_n/Q_n$ biểu diễn số $\alpha$ thì sai số mắc phải sẽ nhỏ hơn $1/(Q_n \cdot Q_{n+1})$. Thí dụ nếu coi $19/11$ ($Q_4 = 11$) gần đúng bằng $\sqrt{3}$ thì, chú ý rằng $26/15$ ($Q_5 = 15$), ta mắc sai số nhỏ hơn $1/(11 \cdot 15) < 0{,}007$, tức là nhỏ hơn $1/100$. Tương tự như vậy, các bạn có thể kiểm tra lại rằng nếu ta biểu diễn số $\sqrt{2}$ bằng giản phân $[1, 2, 2, 2, 2, 2, 2] = 239/169$, thì sai số sẽ nhỏ hơn $1/10^4$; do đó nếu đổi sang số thập phân thì vì $239/169 = 1{,}41420\dots$, nên ta có thể viết $\sqrt{2} \approx 1{,}414$ (cả ba chữ số thập phân đều chính xác).

Đối với số $\pi$, ta có $\pi = [3, 7, 15, 1, 292, 1, 1, \dots]$ nên

$$\begin{aligned}
d_1 &= [3, 7] = \frac{22}{7}, \\
d_2 &= [3, 7, 15] = \frac{333}{106}, \\
d_3 &= [3, 7, 15, 1] = \frac{355}{113}, \\
d_4 &= [3, 7, 15, 1, 292] = \frac{103993}{33102}.
\end{aligned}$$

Do đó, nếu lấy $\pi \approx 22/7$ thì sai số nhỏ hơn $1/(7 \cdot 106) < 0{,}002$; vì $22/7 = 3{,}1428\dots$, nên có thể viết $\pi \approx 3{,}14$ (cả hai chữ số thập phân đều chính xác). Nếu lấy $\pi \approx 355/113$ thì sai số sẽ nhỏ hơn $1/(113 \cdot 33102) < 0{,}0000003$, và vì $355/113 = 3{,}1415929\dots$ nên có thể viết $\pi \approx 3{,}14159$ (cả năm chữ số thập phân đều chính xác).
