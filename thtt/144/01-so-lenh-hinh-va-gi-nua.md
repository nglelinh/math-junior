---
layout: thtt_article
title: "Số, lệnh, hình và gì nữa"
slug: "01-so-lenh-hinh-va-gi-nua"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 144
month: "7–8"
year: 1985
magazine_pages: "1–2"
lang: vi
permalink: /thtt/144/01-so-lenh-hinh-va-gi-nua/
---

Trong các số 139 và 143 của báo THvTT, chúng ta đã từ cách nhìn mới về các số thực quen biết, đi đến các lệnh là những phép biến đổi trên các vectơ. Đó là những lệnh viết thành các bảng dạng $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ trong đó $a, b, c, d$ là các số thực. Ta thấy các lệnh đó có nhiều tính chất lạ như lệnh $i = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ có tính chất $i^2 = -1$, lệnh $e = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ với tính chất $e^2 = 1$ mặc dù $e \ne \pm 1 = \begin{pmatrix} \pm 1 & 0 \\ 0 & \pm 1 \end{pmatrix}$. Lạ mà cũng chả có gì lạ vì $i$ chẳng qua là lệnh: «quay góc $90^\circ$ ngược chiều kim đồng hồ» và $e$ là lệnh: «lấy hình đối xứng qua phân giác thứ nhất». Nhưng chắc các bạn muốn biết: «Lạ nhưng có ích gì?». Tốt lắm! Lòng mong muốn đó thật đáng quý. Nào, chúng ta hãy cùng nhau tiếp tục khám phá lợi ích đó.

Giả sử một vectơ $\overrightarrow{OM}$ có tọa độ là $a, b$ (hình 1). Nếu $\vec{u}$ và $\vec{v}$ là các vectơ đơn vị trên trục hoành và trục tung thì ta có thể viết:

$$\overrightarrow{OM} = a\vec{u} + b\vec{v},$$

nhưng $\vec{v}$ là do $\vec{u}$ quay đi $90^\circ$ ngược chiều kim đồng hồ, vậy $\vec{v} = i\vec{u}$, nên $\overrightarrow{OM} = a\vec{u} + bi\vec{u}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Vectơ OM có tọa độ (a, b) với các vectơ đơn vị u và v">
  <figcaption>Hình 1</figcaption>
</figure>

Chớ hấp tấp viết vế sau thành $(a + bi)\vec{u}$ vì $a + bi$ đối với chúng ta hiện còn vô nghĩa: phải định nghĩa phép *cộng* hai lệnh đó:

*Định nghĩa:* Tổng của hai lệnh đã cho là *một* lệnh duy nhất có tác dụng lên mọi vectơ giống y như việc đem từng lệnh đã cho tác động lên vectơ đã cho rồi cộng (phép cộng vectơ) hai kết quả lại. Phép lấy tổng của hai lệnh đã cho gọi là phép cộng hai lệnh đó.

Với định nghĩa này, ta có thể viết:

$$\overrightarrow{OM} = (a + bi)\vec{u},$$

trong đó $a + bi$ là tổng của hai lệnh $a$ và $bi$. Mỗi số thực có thể xem như một lệnh; bây giờ ta có những lệnh dạng $a + bi$, ứng với chúng ta có các số gì? Vốn hiểu biết của chúng ta về các số, từ số tự nhiên cho đến các số thực rõ ràng là không đủ để trả lời câu hỏi này. Vậy ắt là các bạn đang đứng trước ngưỡng cửa của một phát minh (ít ra cũng là phát minh được một cái gì mới đối với các bạn, những người chỉ mới có kiến thức toán học phổ thông):

*Định nghĩa.* Ứng với mỗi lệnh dạng $a + bi$, ta nói rằng ta có một *số phức* $a + bi$ gồm hai thành phần: *phần thực* $a$ và *phần ảo* $bi$.

Hai số phức $a + bi$ và $c + di$ sẽ gọi là bằng nhau nếu các lệnh tương ứng là như nhau. Các bạn có thể thấy ngay rằng $a + bi = c + di$ khi và chỉ khi $a = c$ và $b = d$.

*Chú ý.* Nếu ta viết các lệnh $a, b, i$ dưới các dạng $\begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix}$, $\begin{pmatrix} b & 0 \\ 0 & b \end{pmatrix}$, $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ thì lệnh $a + bi$ có dạng $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$. Để nghiên cứu tính chất các số phức, ta có thể quay về các lệnh tương ứng. Ví dụ để nghiên cứu tích của hai số phức $(a + bi)$ và $(c + di)$, ta sẽ thực hiện liên tiếp hai lệnh $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ và $\begin{pmatrix} c & -d \\ d & c \end{pmatrix}$ lên một vectơ bất kỳ có tọa độ $(x, y)$. Trước hết, thực hiện lệnh $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$, ta được vectơ có tọa độ $(ax - by,\, bx + ay)$; sau đó thực hiện lệnh $\begin{pmatrix} c & -d \\ d & c \end{pmatrix}$ lên vectơ mới này, ta được vectơ $\bigl(c(ax - by) - d(bx + ay),\, d(ax - by) + c(bx + ay)\bigr)$, tức là vectơ có hoành độ

$$(ac - bd)x - (bc + ad)y$$

và tung độ

$$(ad + bc)x + (ac - bd)y.$$

Ta sẽ được kết quả đó nếu dùng lệnh duy nhất

$$\begin{pmatrix} ac - bd & -(bc + ad) \\ bc + ad & ac - bd \end{pmatrix}.$$

Vậy:

$$(a + bi)(c + di) = (ac - bd) + (bc + ad)i.$$

Ta chú ý rằng hai lệnh $b$ và $i$ (hay $d$ và $i$) là giao hoán được và nếu thực hiện phép nhân $(a + bi)(c + di)$ theo quy tắc nhân thông thường rồi thay $i^2$ bằng $-1$ thì ta cũng được kết quả như trên. Vì vậy, từ đây về sau, ta cứ nhân như thông thường rồi ở đâu có $i^2$ thì thay bằng $-1$.

Bằng cách quay về các lệnh, các bạn sẽ thấy rằng phép cộng và phép nhân đối với các số phức có những tính chất quen biết của phép cộng và phép nhân đối với các số thực (giao hoán, kết hợp v.v...).

Bây giờ ta xét một số phức dạng $\cos\varphi + i\sin\varphi$. Ta xem nó như một lệnh và đem tác động lên một vectơ $\vec{m}$ nào đó. Ta được vectơ $(\cos\varphi + i\sin\varphi)\vec{m} = \cos\varphi\cdot\vec{m} + \sin\varphi\cdot\vec{n}$, trong đó $\vec{n} = i\vec{m}$ là vectơ có được bằng cách quay $\vec{m}$ đi $90^\circ$ ngược chiều kim đồng hồ (hình 2). Đó chính là vectơ $\vec{p}$ có được bằng cách quay $\vec{m}$ đi một góc $\varphi$ (hình 2). Vậy $\cos\varphi + i\sin\varphi$ là lệnh: «quay đi một góc $\varphi$».

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/144/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Phép quay vectơ m đi góc phi thành vectơ p và 90 độ thành vectơ n">
  <figcaption>Hình 2</figcaption>
</figure>

Nếu $k$ là một số nguyên dương thì rõ ràng ta có công thức sau đây, gọi là công thức Moivre:

$$\cos k\varphi + i\sin k\varphi = (\cos\varphi + i\sin\varphi)^k.$$

Vì rằng vế thứ nhất là lệnh «quay góc $k\varphi$» còn vế thứ hai là lệnh «quay $k$ lần liên tiếp, mỗi lần quay góc $\varphi$». Rõ ràng hai lệnh đó có kết quả như nhau.

Nếu như bạn dùng công thức cộng cung để diễn tả $\cos k\varphi$, $\sin k\varphi$ theo $\cos\varphi$ và $\sin\varphi$ thì rất vất vả, nhất là với $k$ lớn, vả chăng bạn không có được công thức tổng quát. Còn ở đây, nếu bạn nào đã biết nhị thức Newton thì bạn đó thấy ngay rằng chỉ việc khai triển vế sau theo nhị thức Newton, thay mọi $i^2$ bằng $-1$ rồi viết rằng phần thực hai vế bằng nhau là có $\cos k\varphi$ và phần ảo hai vế cũng bằng nhau là có $\sin k\varphi$. Các bạn tự làm lấy. Nếu chưa biết nhị thức Newton thì có thể giải quyết khi $k$ có một giá trị cụ thể. Chẳng hạn với $k = 7$, ta có:

$$\begin{aligned}
\cos 7\varphi + i\sin 7\varphi &= \cos^7\varphi + 7\cos^6\varphi(i\sin\varphi) + 21\cos^5\varphi(i\sin\varphi)^2 + 35\cos^4\varphi(i\sin\varphi)^3 \\
&\quad + 35\cos^3\varphi(i\sin\varphi)^4 + 21\cos^2\varphi(i\sin\varphi)^5 + 7\cos\varphi(i\sin\varphi)^6 + (i\sin\varphi)^7 \\
&= \bigl(\cos^7\varphi - 21\cos^5\varphi\sin^2\varphi + 35\cos^3\varphi\sin^4\varphi - 7\cos\varphi\sin^6\varphi\bigr) \\
&\quad + i\bigl(7\cos^6\varphi\sin\varphi - 35\cos^4\varphi\sin^3\varphi + 21\cos^2\varphi\sin^5\varphi - \sin^7\varphi\bigr).
\end{aligned}$$

Vậy

$$\begin{aligned}
\cos 7\varphi &= \cos^7\varphi - 21\cos^5\varphi\sin^2\varphi + 35\cos^3\varphi\sin^4\varphi - 7\cos\varphi\sin^6\varphi, \\
\sin 7\varphi &= 7\cos^6\varphi\sin\varphi - 35\cos^4\varphi\sin^3\varphi + 21\cos^2\varphi\sin^5\varphi - \sin^7\varphi.
\end{aligned}$$

Còn rất nhiều lợi ích khác của số phức mà bạn sẽ thấy khi lên học Đại học.
