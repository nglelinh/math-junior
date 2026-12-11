---
layout: thtt_article
title: "Nhị thức Niutơn với các hàm số Sin và Cosin"
slug: "09-nhi-thuc-niuton-voi-cac-ham-so-sin-va-cosin"
section: "Chuyên đề toán học"
author: "Nguyễn Công Sú (Hà Nội)"
issue: 249
month: "03"
year: 1998
magazine_pages: "17, 19"
pages: "17, 19"
lang: vi
permalink: /thtt/249/09-nhi-thuc-niuton-voi-cac-ham-so-sin-va-cosin/
---

Trong rất nhiều các công thức lượng giác đã biết, ta lưu ý đến hai công thức:
$$\cos(A + B) = \cos A \cos B - \sin A \sin B \qquad (1)$$
$$\sin(A + B) = \sin A \cos B + \cos A \sin B \qquad (1')$$

Từ đó ta có:
$$\cos 2x = \cos^2 x - \sin^2 x \qquad (2)$$
$$\sin 2x = 2\sin x \cos x \qquad (2')$$

Với các phân tích liên tiếp, có thể dẫn đến:
$$\cos 3x = \cos(2x + x) = \cos^3 x - 3\sin^2 x \cos x \qquad (3)$$
$$\sin 3x = \sin(2x + x) = 3\cos^2 x \sin x - \sin^3 x \qquad (3')$$
$$\cos 4x = \cos(3x + x) = \cos^4 x - 6\cos^2 x \sin^2 x + \sin^4 x \qquad (4)$$
$$\sin 4x = \sin(3x + x) = 4\cos^3 x \sin x - 4\cos x \sin^3 x \qquad (4')$$
$$\cos 5x = \cos(4x + x) = \cos^5 x - 10\cos^3 x \sin^2 x + 5\cos x \sin^4 x \qquad (5)$$
$$\sin 5x = \sin(4x + x) = 5\cos^4 x \sin x - 10\cos^2 x \sin^3 x + \sin^5 x \qquad (5')$$

Các công thức trên và các biến đổi tương đương của chúng thường được sử dụng trong việc giải các bài tập lượng giác, đặc biệt là trong các bài thi tuyển sinh vào các trường đại học, cao đẳng và trung học chuyên nghiệp. Để làm giảm nhẹ việc nhớ các công thức trên ta có thể lưu ý tới tính quy luật được rút ra trên cơ sở viết lại các công thức đó dưới dạng bảng sau:

| Hàm | Khai triển |
|---|---|
| $\sin 2x$ | $2\sin x \cos x$ |
| $\cos 2x$ | $\cos^2 x - \sin^2 x$ |
| $\sin 3x$ | $3\cos^2 x \sin x - \sin^3 x$ |
| $\cos 3x$ | $\cos^3 x - 3\cos x \sin^2 x$ |
| $\sin 4x$ | $4\cos^3 x \sin x - 4\cos x \sin^3 x$ |
| $\cos 4x$ | $\cos^4 x - 6\cos^2 x \sin^2 x + \sin^4 x$ |
| $\sin 5x$ | $5\cos^4 x \sin x - 10\cos^2 x \sin^3 x + \sin^5 x$ |
| $\cos 5x$ | $\cos^5 x - 10\cos^3 x \sin^2 x + 5\cos x \sin^4 x$ |

Nếu trong mỗi cặp $(\cos mx, \sin mx)$ ở trên ta tiến hành liệt kê xen kẽ các hệ số của các hạng tử (không kể dấu) từ $\cos mx$ sang $\sin mx$ ta được:
$$\begin{array}{ccccccccccc}
& & & & 1 & & 2 & & 1 & & \\
& & & 1 & & 3 & & 3 & & 1 & \\
& & 1 & & 4 & & 6 & & 4 & & 1 \\
& 1 & & 5 & & 10 & & 10 & & 5 & & 1
\end{array}$$

Có thể thấy ngay rằng đây chính là tam giác số học (hay tam giác Pascal) trong công thức khai triển Niutơn quen thuộc của $(\cos x + \sin x)^m$ với $m = 2, 3, 4, 5$.

Ngoài ra biểu thức trong vế phải của $\sin mx, \cos mx$ là hai nửa của khai triển Niutơn mà ứng với $\sin mx$ là các hạng tử đứng ở vị trí chẵn, còn ứng với $\cos mx$ là vị trí lẻ, chỉ khác là dấu của các hạng tử đó được gán lại theo trật tự luân phiên từ $+$ đến $-$.

**Ví dụ.** Chẳng hạn với $m = 5$ ta có:
$$(\cos x + \sin x)^5 = \cos^5 x + 5\cos^4 x \sin x + 10\cos^3 x \sin^2 x + 10\cos^2 x \sin^3 x + 5\cos x \sin^4 x + \sin^5 x,$$
thì theo quy luật trên ứng với $\sin 5x$ sẽ là $5\cos^4 x \sin x,\; 10\cos^2 x \sin^3 x,\; \sin^5 x$ và ứng với $\cos 5x$ sẽ là $\cos^5 x,\; 10\cos^3 x \sin^2 x,\; 5\cos x \sin^4 x$.
Theo quy luật luân phiên của dấu ta được:
$$\sin 5x = 5\cos^4 x \sin x - 10\cos^2 x \sin^3 x + \sin^5 x,$$
$$\cos 5x = \cos^5 x - 10\cos^3 x \sin^2 x + 5\cos x \sin^4 x.$$

Hoàn toàn có thể chứng minh bằng quy nạp toán học cho một quy luật tổng quát sau:

**Quy tắc:** *Nếu viết biểu thức khai triển Niutơn cho $(\cos x + \sin x)^m$ thì các hạng tử đứng ở vị trí lẻ được viết với dấu theo trật tự luân phiên $+ - + \dots$ sẽ cho ta biểu thức của $\cos mx$, còn các hạng tử đứng ở vị trí chẵn cùng với quy luật dấu luân phiên như trên sẽ cho ta biểu thức của $\sin mx$.*

Thử áp dụng quy tắc trên để tính $\cos 6x$ và $\sin 6x$:
Trước hết ta có:
$$(\cos x + \sin x)^6 = \cos^6 x + 6\cos^5 x \sin x + 15\cos^4 x \sin^2 x + 20\cos^3 x \sin^3 x + 15\cos^2 x \sin^4 x + 6\cos x \sin^5 x + \sin^6 x.$$
Ở đây đứng ở vị trí lẻ sẽ là: $\cos^6 x,\; 15\cos^4 x \sin^2 x,\; 15\cos^2 x \sin^4 x,\; \sin^6 x$; và ở vị trí chẵn là: $6\cos^5 x \sin x,\; 20\cos^3 x \sin^3 x,\; 6\cos x \sin^5 x$.
Như vậy khi gán dấu ta được:
$$\cos 6x = \cos^6 x - 15\cos^4 x \sin^2 x + 15\cos^2 x \sin^4 x - \sin^6 x,$$
$$\sin 6x = 6\cos^5 x \sin x - 20\cos^3 x \sin^3 x + 6\cos x \sin^5 x.$$

Với $m$ là một nguyên dương bất kì ta có:
$$\cos mx = \cos^m x - \frac{m(m - 1)}{1 \cdot 2}\cos^{m-2} x \sin^2 x + \frac{m(m - 1)(m - 2)(m - 3)}{1 \cdot 2 \cdot 3 \cdot 4}\cos^{m-4} x \sin^4 x - \dots$$
$$\sin mx = \frac{m}{1}\cos^{m-1} x \sin x - \frac{m(m - 1)(m - 2)}{1 \cdot 2 \cdot 3}\cos^{m-3} x \sin^3 x + \frac{m(m - 1)(m - 2)(m - 3)(m - 4)}{1 \cdot 2 \cdot 3 \cdot 4 \cdot 5}\cos^{m-5} x \sin^5 x - \dots$$

Như vậy đó cũng là một ứng dụng thú vị của công thức khai triển Niutơn trong lượng giác.

**LTS:** *Các bạn hiểu biết về số phức có thể dùng công thức Moivre: $(\cos x + i\sin x)^n = \cos(nx) + i\sin(nx)$ và khai triển nhị thức Niutơn để thấy ngay các kết quả trên.*
