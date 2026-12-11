---
layout: thtt_article
title: "Chuyện lạ mà quen"
slug: "01-chuyen-la-ma-quen"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 114
month: "5–6"
year: 1980
magazine_pages: "1–3"
lang: vi
permalink: /thtt/114/01-chuyen-la-ma-quen/
---

Trong toán học, có nhiều cái mới đầu rất lạ, thậm chí thấy vô lý nữa, nhưng nếu có một tầm nhìn rộng hơn thì lạ sẽ chóng trở thành quen, vô lý trở thành có lý. Chẳng hạn như qua bài nói chuyện: «Số ảo ngu ngốc hay thông minh» (TH và TT số 1, 1964) và bài: «Tầm quan trọng của một cách nhìn» (TH và TT số 3–4, 1978), các bạn trẻ đã thấy rằng số $i = \sqrt{-1}$ là rất có lý và rồi các bạn cũng chóng quen với nó. Trong bài này, tôi sẽ đi sâu thêm vào một sự kiện lạ mà lại quen đã gặp trong bài: «Tầm quan trọng của một cách nhìn».

Ở trường phổ thông, chắc các bạn đều biết định lý: «Điều kiện ắt có và đủ để một tích hai thừa số triệt tiêu là ít nhất một trong hai thừa số đó triệt tiêu». Cụ thể là:

$$
ab = 0 \text{ khi và chỉ khi }
\begin{cases}
a = 0,\; b \ne 0, \\
\text{hoặc } a \ne 0,\; b = 0, \\
\text{hoặc } a = b = 0.
\end{cases}
\tag{1}
$$

Hiển nhiên là không thể xảy ra:

$$
ab = 0 \quad \text{khi } a \ne 0 \text{ và } b \ne 0. \tag{2}
$$

Định lý trên rất quan trọng, chẳng hạn, nó là cơ sở cho những việc làm quen thuộc như từ

$$
ab = ac \tag{3}
$$

suy ra được

$$
b = c \tag{4}
$$

nếu bảo đảm rằng $a \ne 0$. Những học sinh kém thường quên mất điều kiện $a \ne 0$ vì không nắm vững cơ sở nói trên.

Quả vậy, từ (3) có thể suy ra:

$$
ab - ac = 0
$$

hay

$$
a(b - c) = 0
$$

và vì $a \ne 0$ nên theo định lý trên suy ra

$$
b - c = 0
$$

hay

$$
b = c.
$$

Nếu như có một thứ số học hay đại số nào đó mà ở đây có thể xảy ra sự kiện (2) thì trong thứ số học hay đại số đó, từ (3) chưa thể suy ra (4) mặc dù biết chắc rằng $a \ne 0$. Ái chà! Nếu có thứ số học hay đại số đó thì rắc rối quá nhỉ. Trong số học hay đại số thông thường thiếu cảnh giác thì đã dễ mắc sai lầm là cứ ước lược bừa đi một thừa số chung có mặt ở cả hai vế của một đẳng thức mà quên xét xem thừa số đó có triệt tiêu hay không, huống chi là ở đây thì lại càng phải cảnh giác gấp bội. Không may (cho những ai lười suy nghĩ) và may thay (cho những bạn không ngại gian khổ đi vào những cái mới lạ) là có những số học và đại số như thế. Sau đây sẽ nêu ra hai ví dụ:

### Ví dụ 1

Ta đem chia tất cả các số nguyên cho $18$. Các số dư có thể là $0, 1, 2, 3, 4, \dots, 15, 16, 17$. Tập hợp tất cả các số nguyên cho cùng một số dư $p$ (khi đem chia cho $18$) sẽ gọi là *lớp $p$* và ký hiệu là $\{p\}$. Như vậy, ta có tất cả $18$ lớp:

$$
\{0\},\; \{1\},\; \{2\},\; \dots,\; \{15\},\; \{16\},\; \{17\}.
$$

Nếu lấy một số nguyên thuộc lớp $p$ tức là một số có dạng $18k + p$ nhân với một số nguyên thuộc lớp $q$, tức là một số dạng $18l + q$ thì dĩ nhiên ta được một số nguyên thuộc lớp $r$ trong đó $r$ là số dư có được khi đem chia tích $pq$ cho $18$. Lớp $\{r\}$ đó sẽ gọi là *tích* của hai lớp $\{p\}, \{q\}$. Rõ ràng, ở đây, có thể xảy ra $ab = 0$ với $a \ne 0, b \ne 0$ như $a = \{2\}, b = \{9\}$ hay $a = \{3\}, b = \{6\}$.

### Ví dụ 2

Ta hãy nhắc lại ở đây một vài ý đã nêu ra ở bài: «Tầm quan trọng của một cách nhìn»: Với các số quen thuộc (các số thực), ta hãy nâng tầm nhìn lên: coi các số đó là những lệnh; ví dụ $2$ là một «lệnh». Đem lệnh đó đặt trước một vectơ $\vec{V}$ nào đó thì tức là ra lệnh phải giữ nguyên phương, hướng của vectơ đó nhưng phải nhân đôi chiều dài của nó lên. Nếu ta ra hai cái lệnh liên tiếp, ví dụ $2$ và $3$ đối với một vectơ $\vec{V}$: $3(2\vec{V})$ thì tức là sau khi đã nhân chiều dài của $\vec{V}$ lên gấp đôi (giữ nguyên phương hướng), lại phải nhân chiều dài của vectơ mới $2\vec{V}$ lên gấp ba (giữ nguyên phương hướng). Kết quả là ta nhân chiều dài của $\vec{V}$ lên gấp sáu (giữ nguyên phương hướng); kết quả này tương đương với việc đem áp dụng lệnh $6$ đối với $\vec{V}$. Mà $6 = 3 \times 2$. Vậy, với tầm nhìn mới, phải xem việc nhân hai số thực như là việc thực hiện liên tiếp hai lệnh ứng với hai số thực đó.

Với các số thực, ta chỉ được những lệnh mà hiệu lực khá hạn chế vì mỗi lệnh đó chỉ biến được một vectơ thành một vectơ cùng phương, chứ không thể thành một vectơ khác phương, chẳng hạn như dù $a$ là số thực nào đi nữa thì góc $\alpha$ giữa hai vectơ $\vec{V}$ và $a\vec{V}$ cũng chỉ có thể lấy hai giá trị: hoặc $\alpha = 0^\circ$, hoặc $\alpha = 180^\circ$. Để cho góc $\alpha$ có thể lấy những giá trị khác $0^\circ$ và $180^\circ$, thì phải có những lệnh mới. Để tạo ra được những lệnh mới này, ta chú ý rằng việc mỗi lệnh cũ (số thực) tác động lên một vectơ tương đương với việc lệnh đó tác động lên tọa độ của vectơ ấy (khi mà vectơ đã cho nằm trên một trục có định hướng trên đó có chọn gốc tọa độ và đơn vị). Vì vậy, hướng mở rộng các lệnh cũ để có các lệnh mới là từ cá thể các số thực tác động lên tọa độ của một vectơ trên một trục chuyển lên «tập thể» các số thực tác động lên các tọa độ của một vectơ trong một mặt phẳng (trong đó đã cho hai trục tọa độ).

«Tập thể» đó là một bảng số thực $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$.

Các lệnh mới là những bảng như vậy. Đem một lệnh đó tác động lên một vectơ $\vec{V}$ có tọa độ là $x, y$:

$$
\begin{pmatrix} a & b \\ c & d \end{pmatrix} \vec{V}
$$

thì được một vectơ $\vec{V}'$ có tọa độ $x', y'$ như sau:

$$
\begin{cases}
x' = ax + by, \\
y' = cx + dy.
\end{cases}
\tag{5}
$$

Nếu $b = c = 0$ và $d = a$ thì lúc đó:

$$
x' = ax, \qquad y' = ay,
$$

tức là $\vec{V}' = a\vec{V}$. Vậy một lệnh cũ $a$ (số thực $a$) tương đương với một lệnh mới có dạng đặc biệt:

$$
\begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix}.
$$

Đặc biệt, lệnh cũ $0$ (làm triệt tiêu mọi vectơ) tương đương với lệnh mới $\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$:

$$
\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} \vec{V} = 0\vec{V} = \vec{0} \quad \text{với mọi vectơ } \vec{V}.
$$

Ta sẽ có tích hai lệnh $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ và $\begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix}$ bằng cách thực hiện liên tiếp hai lệnh đó: thực hiện lệnh $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ đối với vectơ $\vec{V}$ (có tọa độ $x, y$), ta được vectơ $\vec{V}'$ có tọa độ $x', y'$ theo (5); tiếp đó ta thực hiện lệnh $\begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix}$ đối với vectơ $\vec{V}'$ và được vectơ $\vec{V}''$ có tọa độ $x'', y''$ như sau:

$$
x'' = a'x' + b'y', \qquad y'' = c'x' + d'y'.
$$

Thay $x'$ và $y'$ bằng các giá trị ở (5), ta được:

$$
\begin{aligned}
x'' &= a'(ax + by) + b'(cx + dy) = (aa' + cb')x + (ba' + db')y, \\
y'' &= c'(ax + by) + d'(cx + dy) = (ac' + cd')x + (bc' + dd')y.
\end{aligned}
$$

Vậy

$$
\begin{pmatrix} a' & b' \\ c' & d' \end{pmatrix} \begin{pmatrix} a & b \\ c & d \end{pmatrix}
= \begin{pmatrix} aa' + cb' & ba' + db' \\ ac' + cd' & bc' + dd' \end{pmatrix}. \tag{6}
$$

Bây giờ thì dễ thấy rằng với các lệnh mới này có thể xảy ra $ab = 0$ với $a \ne 0, b \ne 0$. Ví dụ:

$$
a = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{pmatrix}, \qquad
b = \begin{pmatrix} 1/2 & -1/2 \\ -1/2 & 1/2 \end{pmatrix}.
$$

Cứ việc đem nhân hai lệnh này theo qui tắc (6) thì thấy ngay: $ab = 0$.

Sự kiện này chả có gì lạ. Ta chú ý rằng vectơ $\vec{V}' = b\vec{V}$ chính là hình chiếu vuông góc của $\vec{V}$ lên phân giác thứ hai, còn $\vec{V}'' = a\vec{V}'$ chính là hình chiếu vuông góc của $\vec{V}'$ lên phân giác thứ nhất. Rõ ràng là nếu ta chiếu vuông góc một vectơ xuống một đường thẳng nào đó, tiếp đó, lại chiếu vuông góc hình chiếu này xuống một đường thẳng thứ hai vuông góc với đường thẳng thứ nhất thì kết quả cuối cùng sẽ là vectơ $\vec{0}$. Với nhận xét này, ta có thể tìm nhiều ví dụ khác, chỉ việc chọn lấy hai đường thẳng vuông góc bất kỳ để thực hiện liên tiếp hai phép chiếu vuông góc theo thứ tự xuống đó.

Nếu hai đường đó làm với trục hoành các góc $\alpha$ và $\pi/2 + \alpha$ thì dễ dàng tính ra rằng:

$$
a = \begin{pmatrix} \cos^2\alpha & \sin\alpha\cos\alpha \\ \sin\alpha\cos\alpha & \sin^2\alpha \end{pmatrix}, \qquad
b = \begin{pmatrix} \sin^2\alpha & -\sin\alpha\cos\alpha \\ -\sin\alpha\cos\alpha & \cos^2\alpha \end{pmatrix}.
$$

Cho $\alpha = \pi/4$, ta được lại ví dụ ở trên. Nếu cho $\alpha = 0$ ta được:

$$
a = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \qquad
b = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}.
$$

Ở đây, ta chú ý rằng $ab = ba = 0$ vì trong hai phép chiếu vuông góc xuống hai đường thẳng vuông góc với nhau, ta thực hiện phép chiếu nào trước cũng được, kết quả đều được vectơ $\vec{0}$. Nhưng không phải bao giờ cũng vậy. Có thể xảy ra $ab = 0$ nhưng $ba \ne 0$. Chẳng hạn nếu $b$ là lệnh: chiếu vuông góc (vectơ $\vec{V}$) xuống một đường thẳng $D$ làm với trục hoành góc $\alpha$, còn $a$ là lệnh: chiếu song song theo phương của $D$ xuống một đường thẳng $D'$ làm với trục hoành góc $\beta$ (h. 1) thì rõ ràng là $ab = 0$ vì $b\vec{V}$ là một vectơ nằm trên đường thẳng $D$ nên $a(b\vec{V})$ là vectơ $\vec{0}$. Nhưng nói chung $ba \ne 0$ vì $a\vec{V}$ nói chung không vuông góc với $D$ (h. 1), trừ trường hợp $\beta - \alpha = (2k + 1)\pi/2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/114/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Phép chiếu vuông góc bV xuống đường thẳng D và phép chiếu song song aV theo phương D xuống đường thẳng D'">
  <figcaption>Hình 1</figcaption>
</figure>

Chịu khó tính toán cụ thể, bạn sẽ thấy rằng ở đây:

$$
a = \begin{pmatrix}
\dfrac{\sin\alpha\cos\beta}{\sin(\alpha - \beta)} & \dfrac{-\cos\alpha\cos\beta}{\sin(\alpha - \beta)} \\[10pt]
\dfrac{\sin\alpha\sin\beta}{\sin(\alpha - \beta)} & \dfrac{-\cos\alpha\sin\beta}{\sin(\alpha - \beta)}
\end{pmatrix},
\qquad
b = \begin{pmatrix}
\cos^2\alpha & \sin\alpha\cos\alpha \\
\sin\alpha\cos\alpha & \sin^2\alpha
\end{pmatrix}
$$

và bạn có thể thử trực tiếp bằng cách áp dụng qui tắc (6) để thấy $ab = 0$ còn $ba \ne 0$.

Rõ ràng ở đây, chỉ một vấn đề như vấn đề khi nào thì có thể chuyển từ (3) sang (4) cũng đã khá phức tạp. Chắc các bạn đều không ngại sự phức tạp đó mà trái lại đều sung sướng thấy hé mở ra một chân trời mới. $ab = 0$ với $a \ne 0, b \ne 0$ nhưng $ba \ne 0$ cũng lạ đấy nhưng cũng quen đấy. Cách nhìn và tầm nhìn quan trọng biết bao nhiêu.
