---
layout: thtt_article
title: "Một cách nhìn khác «Định lý hàm số côsin»"
slug: "06-mot-cach-nhin-khac-dinh-ly-ham-so-cosin"
section: "Bạn đọc tìm tòi"
author: "Lê Quốc Hán"
issue: 126
month: "7–8"
year: 1982
magazine_pages: "16"
lang: vi
permalink: /thtt/126/06-mot-cach-nhin-khac-dinh-ly-ham-so-cosin/
---

Có lẽ không thể liệt kê hết các ứng dụng của định lý hàm số côsin trong việc giải toán. Tuy nhiên, tôi cũng xin đóng góp một cách nhìn khác về định lý này, và từ đó suy ra thêm những ứng dụng của nó.

## 1. Từ định lý «Hàm số côsin» chuyển thành định lý «Hàm số côtang»

Giả sử $a, b, c$ là 3 cạnh của tam giác $ABC$. Thế thì:

$$a^2 = b^2 + c^2 - 2bc\cos A = b^2 + c^2 - 4 \cdot \left(\frac{1}{2}bc\sin A\right)\frac{\cos A}{\sin A} \Rightarrow a^2 = b^2 + c^2 - 4S\cot A,$$

trong đó $S$ là diện tích tam giác $ABC$. Tương tự:

$$b^2 = a^2 + c^2 - 4S\cot B, \qquad c^2 = a^2 + b^2 - 4S\cot C.$$

## 2. Làm mạnh một bất đẳng thức quen thuộc

Từ các kết quả trên, ta có:

$$a^2 + b^2 + c^2 = 4S(\cot A + \cot B + \cot C).$$

Nhưng nếu $A, B, C$ là 3 góc của một tam giác, thì $\cot A + \cot B + \cot C \ge \sqrt{3}$ (hãy chứng minh), nên

$$a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S. \tag{1}$$

Bất đẳng thức này đối với các bạn không có gì là lạ.

Điều thú vị hơn, là ở chỗ, nếu thêm vào vế phải một lượng không âm mới:

$$Q = (a - b)^2 + (b - c)^2 + (c - a)^2$$

thì ta vẫn có

$$a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S + Q. \tag{2}$$

Thật vậy, khi đó

$$\begin{aligned}
a^2 + b^2 + c^2 - Q &= 2(bc + ca + ab) - (a^2 + b^2 + c^2) \\
&= 4S\left(\frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin C}\right) - 4S(\cot A + \cot B + \cot C) \\
&= 4S\left[\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right] \ge 4\sqrt{3}\,S,
\end{aligned}$$

bởi vì: Nếu $A + B + C = \pi$ thì

$$\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2} = 1,$$

và do đó từ $x^2 + y^2 + z^2 \ge xy + yz + zx \Rightarrow (x + y + z)^2 \ge 3(xy + yz + zx)$ ta có

$$\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} \ge \sqrt{3}.$$

So với $(1)$, ta thấy $(2)$ mạnh hơn nhiều.

Đến đây, nảy ra câu hỏi: liệu có biểu thức nào bé hơn $a^2 + b^2 + c^2$ mà vẫn lớn hơn $4\sqrt{3}\,S$ không? Ta nghĩ ngay đến biểu thức:

$$ab + bc + ca.$$

Mặc dù có $ab + bc + ca \le a^2 + b^2 + c^2$ nhưng vẫn có:

$$ab + bc + ca \ge 4\sqrt{3}\,S. \tag{3}$$

Bạn có thể kiểm tra được điều đó không? Riêng tôi, tôi xin mách với bạn cách chứng minh một bất đẳng thức mạnh hơn, mà từ đó suy được ra $(3)$; đó là:

$$ab + bc + ca \ge 4\sqrt{3}\,S + P \tag{4}$$

trong đó $P = \frac{1}{2}Q \ge 0$.

Thật vậy, ta có $(ab + bc + ca) - P = 2(ab + bc + ca) - (a^2 + b^2 + c^2) \ge 4\sqrt{3}\,S$ (chứng minh trên).

## 3. Vài ứng dụng khác

Nhìn vào «định lý hàm số côtang», bạn có thể nghĩ rằng chỉ những bài toán nào có liên quan đến diện tích hay hàm số côtang của các góc trong tam giác mới dùng đến nó. Thật ra không phải hoàn toàn như vậy. Ta lấy bài toán đã từng được chọn làm đề thi toán quốc tế làm ví dụ:

*«Cho một tam giác vuông $ABC$, cạnh huyền $a$ được chia làm $n$ đoạn bằng nhau ($n$ là một số lẻ). Gọi $\alpha$ là góc mà từ điểm $A$ ta nhìn thấy đoạn thẳng (một trong $n$ đoạn bằng nhau nói trên) có chứa điểm giữa của cạnh huyền. Chứng minh rằng: $\tan\alpha = \dfrac{4nh}{(n^2 - 1)a}$, trong đó $h$ là đường cao của tam giác.»*

Đáp án bài này khá dài. Thật ra có thể giải gọn hơn như sau: Gọi đoạn thẳng đó là $DE$ và điểm giữa cạnh huyền là $M$. Trong tam giác $ADE$ có:

$$\begin{aligned}
DE^2 &= AD^2 + AE^2 - 4S_{\triangle ADE}\cot\alpha \\
&= 2AM^2 + \frac{DE^2}{2} - \frac{4S_{ABC}\cot\alpha}{n} \\
\Rightarrow \tan\alpha &= \frac{1}{\cot\alpha} = \frac{4S_{ABC}/n}{2AM^2 - DE^2/2} \\
&= \frac{4ah/(2n)}{2(a/2)^2 - a^2/(2n^2)} = \frac{4nh}{(n^2 - 1)a}.
\end{aligned}$$

Bây giờ, bạn hãy dùng «định lý hàm số côtang» nói trên để giải các bài toán sau:

1. Nếu $m_a, m_b, m_c$ là các trung tuyến của một tam giác có diện tích $S$ và $Q = (m_a - m_b)^2 + (m_b - m_c)^2 + (m_c - m_a)^2$ thì ta có:

$$m_a^2 + m_b^2 + m_c^2 \ge 3\sqrt{3}\,S + Q.$$

2. Nếu $r, r_a, r_b, r_c$ là bán kính vòng tròn nội tiếp tam giác và bàng tiếp các góc $A, B, C$ của tam giác với chu vi $2p$ thì ta có:

$$r(r_a + r_b + r_c) \ge p\sqrt{3}.$$

3. Nếu $A_1, B_1, C_1$ là hình chiếu từ một điểm $M$ trong tam giác $ABC$ xuống cạnh $BC, CA, AB$ thì ta có:

$$\cot\widehat{AA_1 B} + \cot\widehat{BB_1 C} + \cot\widehat{CC_1 A} = 0.$$
