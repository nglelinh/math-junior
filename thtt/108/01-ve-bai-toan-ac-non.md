---
layout: thtt_article
title: "Về bài toán Ác-nôn"
slug: "01-ve-bai-toan-ac-non"
section: "Bài viết chuyên đề"
category: "Bài viết chuyên đề"
author: "Phan Đức Thành"
issue: 108
month: "5–6"
year: 1979
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/108/01-ve-bai-toan-ac-non/
prev_url: /thtt/108/
next_url: /thtt/108/02-tiep-tuc-suy-luan-tren-ban-co/
---

**1.** Nhiều bài toán hay không phải bao giờ cũng hình thành ngay một lúc. Có khi nó xuất phát từ một bài toán dễ. Bằng những thay đổi chút ít hay mở rộng thêm những điều kiện của bài toán dễ đó ta lại thu được những bài toán thú vị.

Trong bài này chúng ta hãy theo dõi quá trình đi tới lời giải của bài toán sau đây do V. I. Ác-nôn đề xuất: *«Hãy mô tả bộ $n$ số tự nhiên sao cho tích của bất kỳ $n - 1$ số trong chúng cộng thêm $1$ chia hết cho số còn lại»*. Ta gọi tắt là *bài toán $A(n)$*.

Bài toán $A(n)$ đã có lời giải khi $n$ nhỏ, chẳng hạn khi $n = 2, 3, 4$. Đó là các bài toán dễ. Tuy nhiên *với $n$ bất kỳ $A(n)$ vẫn còn là bài toán chưa có lời giải*.

Cũng như đứng trước nhiều bài toán khó khác, ta thử bằng phương pháp của «nhà nghiên cứu», xuất phát từ việc quan sát, phân tích lời giải của bài toán $A(2)$, $A(3)$, $A(4)$ mà *tiếp cận* tới lời giải của bài toán trong trường hợp tổng quát.

## 2. Lời giải của bài toán $A(n)$ khi $n = 2, 3, 4$

$A(2)$ là một bài toán khá dễ. Nó có nghiệm là $(1, 1)$, $(1, 2)$ và $(2, 3)$.

Bây giờ ta chuyển sang xét bài toán $A(3)$.

Trước hết ta hãy tạm gác các nghiệm có chứa $1$.

Giả sử $(x, y, z)$ là một nghiệm nào đấy của bài toán $A(3)$. Dễ dàng nhận thấy rằng bất kỳ hai số trong bộ ba đó phải nguyên tố cùng nhau. Vậy có thể xem $2 \le x < y < z$.

Từ điều kiện của bài toán ta có:

$$\begin{cases}
xy + 1 = k_1 z, \\
xz + 1 = k_2 y, \\
yz + 1 = k_3 x,
\end{cases}$$

trong đó $k_1, k_2, k_3$ là các số tự nhiên.

Nhân các hệ thức ấy theo vế ta có:

$$\begin{aligned}
&xyz(xyz + x + y + z) + xy + yz + xz + 1 = k_1 k_2 k_3 xyz \\
&\Rightarrow xy + yz + xz + 1 \;\vdots\; xyz \\
&\Rightarrow xy + yz + xz + 1 = Axyz \quad (A \text{ là số tự nhiên}) \\
&\Rightarrow \frac{1}{x} + \frac{1}{y} + \frac{1}{z} + \frac{1}{xyz} = A.
\end{aligned}$$

Giá trị lớn nhất của $A$ đạt được khi $x, y, z$ bé nhất, tức là khi $x = 2$, $y = 3$, $z = 4$ (trên thực tế $z \ge 5$). Từ đó:

$$A \le \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{2 \cdot 3 \cdot 4} = \frac{27}{24} \implies A = 1.$$

Vậy $(x, y, z)$ thỏa mãn:

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} + \frac{1}{xyz} = 1. \tag{1}$$

Bây giờ ta chứng minh $x = 2$. Thực vậy, nếu ngược lại, tức là nếu $x \ge 3$ thì $y \ge 4$, $z \ge 5$ nên ta có

$$1 = \frac{1}{x} + \frac{1}{y} + \frac{1}{z} + \frac{1}{xyz} \le \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{3 \cdot 4 \cdot 5} = \frac{48}{60},$$

là điều không thể được. Vậy chỉ có thể $x = 2$.

$$(1) \implies 1 = \frac{1}{2} + \frac{1}{y} + \frac{1}{z} + \frac{1}{2yz} \implies y = 2 + \frac{5}{z - 2} \implies z = 3 \text{ hay } z = 7 \implies y = 7 \text{ hay } y = 3.$$

Vậy nghiệm không chứa $1$ của bài toán $A(3)$ là $(2, 3, 7)$. Nếu kể cả nghiệm chứa $1$ ta còn có ba bộ nữa:

$$(1, 1, 1), \quad (1, 1, 2) \quad \text{và} \quad (1, 2, 3).$$

Đối với bài toán $A(4)$ cũng giải tương tự. Đóng vai trò của phương trình $(1)$ là phương trình:

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} + \frac{1}{u} + \frac{1}{xyzu} = 1.$$

Từ phương trình đó ta thu được nghiệm không chứa $1$ của bài toán là $(2, 3, 7, 43)$. Nếu kể cả nghiệm chứa $1$ ta còn có thêm $(1, 1, 1, 1)$, $(1, 1, 1, 2)$, $(1, 1, 2, 3)$ và $(1, 2, 3, 7)$.

Tương tự đối với bài toán $A(n)$, nghiệm $(x_1, \dots, x_n)$ thỏa mãn phương trình:

$$\frac{1}{x_1} + \dots + \frac{1}{x_n} + \frac{1}{x_1 \dots x_n} = A \qquad (A \text{ là số tự nhiên}). \tag{2}$$

Mệnh đề ngược cũng đúng: Nếu $x_1, \dots, x_n$ là các số tự nhiên thỏa mãn phương trình $(2)$ với một số tự nhiên $A$ nào đấy thì bộ $(x_1, \dots, x_n)$ là nghiệm của bài toán $A(n)$.

Rất đáng tiếc là trong trường hợp $n$ bất kỳ không phải ta luôn có $A = 1$. Trong thực tế $A = 1$ chỉ đối với những $n \le 58$.

## 3. Phân tích bảng nghiệm và hai bổ đề đầu tiên

Bây giờ để dễ quan sát và phân tích ta hãy liệt kê các nghiệm của bài toán $A(2)$, $A(3)$, $A(4)$ dưới dạng một bảng sau:

- $A(2)$: $(1, 1)$, $(1, 2)$, $(2, 3)$
- $A(3)$: $(1, 1, 1)$, $(1, 1, 2)$, $(1, 2, 3)$, $(2, 3, 7)$
- $A(4)$: $(1, 1, 1, 1)$, $(1, 1, 1, 2)$, $(1, 1, 2, 3)$, $(1, 2, 3, 7)$, $(2, 3, 7, 43)$

Từ bảng trên ta nhận thấy rằng trong mỗi cột nghiệm ở hàng dưới nhận được từ nghiệm ở hàng trên bằng cách thêm vào số $1$. Từ đó ta có bổ đề hiển nhiên sau:

**Bổ đề 1.** Nếu bộ $(x_1, \dots, x_k)$ là nghiệm của bài toán $A(k)$ thì bộ $(x_1, \dots, x_k, 1)$ là nghiệm của bài toán $A(k+1)$. Ngược lại nếu trong $k+1$ số là nghiệm của bài toán $A(k+1)$ có chứa $1$ thì sau khi bỏ $1$ đi ta nhận được nghiệm của bài toán $A(k)$.

Còn dãy $(2, 3)$, $(2, 3, 7), \dots$ được phản ánh trong bổ đề sau:

**Bổ đề 2.** Nếu bộ $(x_1, \dots, x_k)$ là nghiệm của bài toán $A(k)$ thì bộ $(x_1, \dots, x_k, x_1 \dots x_k + 1)$ là nghiệm của bài toán $A(k+1)$.

*Chứng minh.* Thực vậy, tích của $k$ số đầu tiên cộng thêm $1$ chia hết cho $x_{k+1}$ theo định nghĩa của số $x_{k+1}$. Bây giờ giả sử $x_{k+1}$ có mặt trong tích. Ta gọi $X_i$ là tích của $k - 1$ số đầu tiên trong đó không chứa $x_i$.

Ta cần chứng minh rằng $X_i x_{k+1} + 1$ chia hết cho $x_i$. Điều đó suy ra từ:

$$x_{k+1} = X_i x_i + 1 \implies X_i x_{k+1} + 1 = X_i (X_i x_i + 1) + 1 = x_i X_i^2 + (X_i + 1),$$

số hạng thứ hai chia hết cho $x_i$ theo điều kiện của bổ đề 2.

Nhờ bổ đề 1 và bổ đề 2 ta nhận thấy rằng xuất phát từ một nghiệm của bài toán $A(k)$ ta thu được hai nghiệm của bài toán $A(k+1)$. Bằng cách ấy xuất phát từ nghiệm của bài toán $A(2)$ ta thu được các nghiệm của bài toán $A(3)$ và kế đó ta thu được các nghiệm của bài toán $A(4)$.

Dễ dàng nhận thấy rằng bằng cách ấy ta thu được *tất cả* các nghiệm của bài toán $A(2)$, $A(3)$, $A(4)$. Tuy nhiên điều đáng tiếc là xuất phát từ nghiệm của bài toán $A(4)$ bằng cách ấy ta thu được *không phải tất cả* các nghiệm của bài toán $A(5)$. Chẳng hạn ngoài nghiệm $(2, 3, 7, 43, 1807)$ thu được theo cách của bổ đề 2 lại còn có nghiệm $(2, 3, 7, 47, 395)$.

Chính lý do đó bắt buộc chúng ta phải tiếp tục khai phá con đường xây dựng nghiệm của bài toán đang xét khi $n$ bất kỳ.

## 4. Thêm một số vào nghiệm của $A(k)$

Giả sử $(x_1, \dots, x_k)$ là nghiệm của bài toán $A(k)$. Đặt $f_k = x_1 \dots x_k$. Ta có:

$$\frac{1}{x_1} + \dots + \frac{1}{x_k} + \frac{1}{f_k} = A. \tag{3}$$

Hơn nữa giả sử $x_{k+1} \ne 1$ sao cho $(x_1, \dots, x_k, x_{k+1})$ lập thành nghiệm của bài toán $A(k+1)$. Ta có:

$$\frac{1}{x_1} + \dots + \frac{1}{x_k} + \frac{1}{x_{k+1}} + \frac{1}{f_k x_{k+1}} = A. \tag{4}$$

Từ $(3)$ và $(4)$ ta suy ra:

$$\frac{1}{x_{k+1}} + \frac{1}{f_k x_{k+1}} = \frac{1}{f_k} \implies x_{k+1} = f_k + 1.$$

Ta lại thu được nghiệm theo bổ đề 2.

Như vậy nếu nghiệm của bài toán $A(k+1)$ nhận được bằng cách thêm một số vào nghiệm của bài toán $A(k)$ thì số này được tạo nên hoặc theo bổ đề 1 hoặc theo bổ đề 2.

Từ đó ta nhận thấy rằng việc thêm vào một số không mang lại cho ta điều gì mới ngoài những điều đã biết ở trên.

## 5. Thêm hai số vào nghiệm của $A(k)$ và Bổ đề 3

Bây giờ ta giả thiết rằng $(x_1, \dots, x_k)$ là nghiệm của bài toán $A(k)$. Ta có:

$$\frac{1}{x_1} + \dots + \frac{1}{x_k} + \frac{1}{f_k} = A. \tag{5}$$

Hơn nữa giả sử $(x_1, \dots, x_k, x_{k+1}, x_{k+2})$ là nghiệm của bài toán $A(k+2)$ trong đó $x_{k+1} \ne 1$, $x_{k+2} \ne 1$. Ta có (với cùng $A$ ở trên):

$$\frac{1}{x_1} + \dots + \frac{1}{x_k} + \frac{1}{x_{k+1}} + \frac{1}{x_{k+2}} + \frac{1}{f_k x_{k+1} x_{k+2}} = A \tag{6}$$

$$\implies \frac{1}{x_{k+1}} + \frac{1}{x_{k+2}} + \frac{1}{f_k x_{k+1} x_{k+2}} = \frac{1}{f_k} \tag{7}$$

$$\implies x_{k+2} = f_k + \frac{f_k^2 + 1}{x_{k+1} - f_k}. \tag{8}$$

Do $x_{k+2}$ phải nguyên nên $d = x_{k+1} - f_k$ là ước của $f_k^2 + 1$. Vậy:

$$\begin{cases}
x_{k+1} = f_k + d, \\
x_{k+2} = f_k + \dfrac{f_k^2 + 1}{d}.
\end{cases} \tag{9}$$

Nhờ các hệ thức $(5)$, $(6)$, $(7)$, $(8)$ và $(9)$ ta đi đến:

**Bổ đề 3.** Giả sử $(x_1, \dots, x_k)$ là nghiệm của bài toán $A(k)$, $f_k = x_1 \dots x_k$ và $d$ là ước của $f_k^2 + 1$, khi đó bộ

$$\left(x_1, \dots, x_k, f_k + d, f_k + \frac{f_k^2 + 1}{d}\right)$$

là nghiệm của bài toán $A(k+2)$.

Ngược lại nếu nghiệm của bài toán $A(k+2)$ nhận được từ một nghiệm nào đấy của bài toán $A(k)$ bằng cách thêm vào hai số khác $1$ thì các số đã thêm vào thỏa mãn đẳng thức $(9)$.

Chú ý rằng $d = 1$ và $d = f_k^2 + 1$ luôn luôn là ước của $f_k^2 + 1$. Đối với các ước này bổ đề 3 không cho ta điều gì mới so với bổ đề 2. Tuy nhiên nếu $f_k^2 + 1$ không phải là số nguyên tố thì bổ đề 3 cho ta một loạt nghiệm mới. Chẳng hạn đối với nghiệm $(2, 3, 7)$ ta có $f_3^2 + 1 = 1765 = 353 \cdot 5$. Xuất phát từ nghiệm này và từ bổ đề 3 ta thu được nghiệm $(2, 3, 7, 47, 395)$ mà ta đã nói đến trong mục 3. Tương tự xuất phát từ nghiệm $(2, 3, 7, 43)$ nhờ bổ đề 3 ta thu được nghiệm $(2, 3, 7, 43, 1823, 193667)$.

**Định nghĩa.** Dãy nghiệm thu được từ nghiệm $(2, 3)$ theo bổ đề 2 được gọi là *nghiệm cơ sở*.

Nếu số $f_k^2 + 1$ là hỗn số thì theo bổ đề 3 ta tách ra được ít nhất là một nhánh nghiệm.

Bằng quy nạp ta chứng minh được rằng $f_{2k}$ có tận cùng bằng $6$ và $f_{2k+1}$ có tận cùng bằng $2$. Từ đó suy ra rằng trong dãy cơ sở tất cả các số $f_{2k+1}^2 + 1$ đều chia hết cho $5$.

Từ tính chất này ta nhận thấy rằng: khi $n$ lẻ nhờ bổ đề 3 từ dãy cơ sở ta tách ra được một nghiệm, nghiệm này nhờ bổ đề 2 sinh ra được một dãy mới các nghiệm.

## 6. Định lý Brótsky

Bây giờ ta đi theo một hướng khác để giải bài toán: Xuất phát từ nghiệm của bài toán $A(n)$ hãy tìm cách thu được một nghiệm khác của bài toán đó. Theo hướng này ta có:

**Định lý (Brótsky).** Giả sử $(x_1, \dots, x_{n-2}, x_{n-1}, x_n)$ là nghiệm thu được từ nghiệm $(x_1, \dots, x_{n-2}, x_{n-1})$ theo bổ đề 2 và $\dfrac{f_{n-2} x_n + 1}{x_{n-1}} = d_1 d_2$.

Nếu hệ phương trình

$$\begin{cases}
f_{n-2} x + 1 = d_1 y, \\
f_{n-2} y + 1 = d_2 x
\end{cases} \tag{10}$$

có nghiệm nguyên thì $(x_1, \dots, x_{n-2}, x, y)$ cũng là nghiệm của bài toán.

*Chứng minh.* Bằng cách nhân các phương trình của hệ $(10)$ ta có:

$$f_{n-2}^2 \cdot x \cdot y + f_{n-2}(x + y) + 1 = \frac{f_{n-2} x_n + 1}{x_{n-1}} xy$$

hay

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{f_{n-2} xy} = -f_{n-2} + \frac{f_{n-2} x_n + 1}{f_{n-2} x_{n-1}}.$$

Chú ý rằng $x_n = f_{n-1} + 1$ và $f_{n-1} = f_{n-2} x_{n-1}$, và nhờ hệ thức

$$\frac{1}{x_1} + \dots + \frac{1}{x_{n-1}} + \frac{1}{f_{n-1}} = A,$$

ta đi đến hệ thức

$$\frac{1}{x_1} + \dots + \frac{1}{x_{n-2}} + \frac{1}{x} + \frac{1}{y} + \frac{1}{f_{n-2} xy} = A.$$

Điều đó chứng tỏ rằng $(x_1, \dots, x_{n-2}, x, y)$ là nghiệm của bài toán $A(n)$.

Nhờ định lý trên xuất phát từ nghiệm $(2, 3, 7, 47, 395, 779731)$ ta thu được một nghiệm khác $(2, 3, 7, 47, 415, 8111)$ của bài toán đó. Nghiệm này không tạo ra được bằng cách dùng bổ đề 3.

Dễ dàng chứng minh được rằng đối với các nghiệm từ dãy cơ sở hệ $(10)$ luôn luôn có nghiệm nguyên.

Cho đến nay chúng ta vẫn chưa biết được bài toán $A(n)$ có bao nhiêu nghiệm với $n$ cho trước (tùy ý). Chúng ta chỉ mới đi được một vài bước trên con đường còn khá dài để tới lời giải của bài toán. Trên bước đường ngắn ngủi đó đã nảy sinh những vấn đề mới đòi hỏi ta phải suy nghĩ lại các phương pháp cũ và tìm kiếm những phương pháp mới.

Chúc các bạn thành công trên chặng đường còn lại.
