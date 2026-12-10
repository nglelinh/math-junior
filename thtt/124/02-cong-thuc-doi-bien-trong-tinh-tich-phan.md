---
layout: thtt_article
title: "Công thức đổi biến trong tính tích phân"
slug: "02-cong-thuc-doi-bien-trong-tinh-tich-phan"
section: "Bạn đọc trao đổi"
author: "Dương Minh Đức"
issue: 124
month: "3–4"
year: 1982
magazine_pages: "3–4"
lang: vi
permalink: /thtt/124/02-cong-thuc-doi-bien-trong-tinh-tich-phan/
---

Tính $\displaystyle \int_0^1 (2x - 1)\, e^{x - x^2}\, dx$ là một câu trong đề thi chính thức môn toán học trong kỳ thi tuyển sinh Đại học và cao đẳng phía Nam tháng 7/1981 thuộc khối B.

Có một số người giải như sau: đặt $g(x) = x - x^2$, và áp dụng công thức đổi biến với hàm $g$ này, ta có:

$$\int_0^1 (2x - 1)\, e^{x - x^2}\, dx = -\int_{g(0)}^{g(1)} e^u\, du = -\int_0^0 e^u\, du = 0.$$

Cách giải này gây ra nhiều tranh luận, vì hàm $g$ không đơn điệu trên khoảng cần xét là $[0, 1]$. Có người cho rằng không thể đổi biến với $g$ không đơn điệu được, và cho một vài thí dụ như $g(x) = x^2$ với tích phân $\displaystyle \int_{-1}^1 x^2\, dx$, $g(x) = \sin x$ với tích phân $\displaystyle \int_0^\pi \sin x\, dx$. Với các thí dụ này, nếu áp dụng phương pháp đổi biến với các hàm $g$ như thế, các tích phân của chúng ta sẽ bằng không, vì sau khi đổi biến các đầu mút lấy tích phân lại bằng nhau, trong khi đó, hiển nhiên là các tích phân này khác không.

Ở đây chúng tôi sẽ trình bày lần lượt các vấn đề sau: Có thể đổi biến với các hàm $g$ không đơn điệu hay không? Nếu có, thì các thí dụ trên có phải là các nghịch lý toán học không? Và sau hết chúng tôi xin đề nghị về công thức đổi biến trong chương trình phổ thông.

## 1. Có thể đổi biến với các hàm $g$ không đơn điệu hay không?

Trong quyển *Cơ sở giải tích toán học*, tập I của G. M. Fichtêngôn, do nhà xuất bản Đại học và Trung học chuyên nghiệp xuất bản tại Hà Nội năm 1977, ở trang 287, có chứng minh một định lý đổi biến, mà chúng tôi xin viết lại dưới dạng sau đây:

**Định lý:** Cho $a, b, c, d$ là bốn số thực, $a \le b$ và $c \le d$. Cho $f$ là một hàm số xác định và liên tục trên $[c, d]$, và $g$ là một hàm số xác định và có đạo hàm liên tục trên $[a, b]$, và $g([a, b]) \subset [c, d]$. Lúc đó:

$$\int_a^b f(g(t))\, g'(t)\, dt = \int_{g(a)}^{g(b)} f(x)\, dx.$$

Cách chứng minh định lý này vô cùng giản dị, chỉ dựa vào khái niệm nguyên hàm và tích phân, chúng ta có thể xem trong tài liệu dẫn bên trên. Như vậy, với $a = c = 0$, $b = d = 1$, $f(x) = e^x$ và $g(x) = x - x^2$, áp dụng định lý nêu trên, cách giải nói trên là đúng.

Dĩ nhiên nếu ai chưa biết định lý trên, nhất là các học sinh phổ thông, và chỉ biết các cách đổi biến số với các hàm $g$ đơn điệu, mà giải theo cách trên, ta phải xem là họ giải sai vì ở đây $g$ không đơn điệu.

## 2. Các thí dụ nêu trên có là các nghịch lý toán học không?

Ta xét thí dụ đầu với $g(x) = x^2$ với tích phân $\displaystyle \int_{-1}^1 x^2\, dx$. Nay giả sử ta có hàm số $f$ liên tục và xác định trên khoảng $[c, d]$ chứa $g([-1, 1]) = [0, 1]$, để cho $\displaystyle \int_{-1}^1 x^2\, dx = \int_{-1}^1 f(g(x))\, g'(x)\, dx$. Lúc đó ta có $f(x^2) = \dfrac{x}{2}$ với mọi $x$ thuộc $[-1, 1]$, đặc biệt, với $x = 1$, ta có $f(1) = \dfrac{1}{2}$, và với $x = -1$ ta có $f(1) = -\dfrac{1}{2}$. Do đó $f$ không xác định tại $1$, vậy không thể có $f$ tương ứng cho công thức đổi biến nêu trên trong trường hợp này. Từ đó, định lý trên không thể áp dụng cho $\displaystyle \int_{-1}^1 x^2\, dx$ với $g(x) = x^2$.

Vậy không có gì là nghịch lý cả, còn thí dụ sau cũng tương tự.

## 3. Góp ý về công thức đổi biến số ở các trường phổ thông

Trong các công thức đổi biến số được trình bày ở các trường phổ thông, hàm $g$ cần phải đơn điệu. Trong khi đó, các trường hợp mà các học sinh thường gặp lại có tất cả các điều kiện của định lý nêu trên, và $g$ lại không đơn điệu. Mặt khác, định lý nêu trên có thể chứng minh rất dễ dàng bằng các khái niệm có sẵn ở chương trình phổ thông. Cho nên chúng tôi nghĩ nên đưa định lý này vào chương trình phổ thông.

Trong các trường đại học và cao đẳng chuyên nghiệp, chúng ta sẽ gặp các trường hợp $f$ phức tạp hơn, lúc đó hãy trình bày công thức đổi biến với các hàm $g$ đơn điệu.

*DƯƠNG MINH ĐỨC*  
*Cán bộ giảng dạy khoa Toán, Đại học Tổng hợp T.P. Hồ Chí Minh.*
