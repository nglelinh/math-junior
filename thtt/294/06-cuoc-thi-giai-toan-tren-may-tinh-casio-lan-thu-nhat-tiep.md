---
layout: thtt_article
title: "Cuộc thi giải toán trên máy tính Casio lần thứ nhất (Tiếp theo kì trước)"
slug: "06-cuoc-thi-giai-toan-tren-may-tinh-casio-lan-thu-nhat-tiep"
section: "Các kì thi toán"
author: "Tạ Duy Phượng (Viện Toán học) — Nguyễn Thế Thạch, Nguyễn Hữu Thảo (Vụ THPT)"
issue: 294
month: "12"
year: 2001
magazine_pages: "8, 3"
pages: "8, 3"
lang: vi
permalink: /thtt/294/06-cuoc-thi-giai-toan-tren-may-tinh-casio-lan-thu-nhat-tiep/
---

## Dạng 4. Khai thác tiềm năng của máy tính điện tử bỏ túi

Kỳ thi này là một thử thách khả năng *sử dụng sáng tạo* thế mạnh của máy tính bỏ túi trong giải quyết các bài toán *có nội dung và ý nghĩa toán học*. Theo chúng tôi, đó cũng là mục đích và ý nghĩa lâu dài của các cuộc thi giải toán trên máy tính bỏ túi.

**Thí dụ 6 (Lớp 6, 7, 8).** Cho dãy số $u_1 = 144;\; u_2 = 233;\; \dots;\; u_{n+1} = u_n + u_{n-1}$ với $n \ge 2$.
a) Hãy lập một quy trình bấm phím để tính $u_{n+1}$.
b) Tính $u_{12}, u_{37}, u_{38}$ và $u_{39}$.

Đây chính là dãy số Fibonacci (dãy số Lucas), xuất phát từ bài toán "thỏ đẻ con" với nhiều tính chất toán học sâu sắc liên quan đến nhiều ứng dụng thực tế thú vị. Quy trình bấm phím rất đơn giản: `144 [M+] 233` và lặp lại dãy phím `[M+] [+] [MR]` đã được giới thiệu trên báo Toán học và Tuổi trẻ. Dùng công thức số hạng tổng quát của dãy số Fibonacci trong dạng căn thức thì sẽ được đáp số là những số gần đúng (số thỏ không phải là số nguyên!). Đây chính là điểm mạnh của máy tính (khả năng tính toán chuẩn xác theo thuật toán và chương trình) so với các phương pháp toán học khác (thí dụ, so với tính toán theo công thức có chứa căn thức,...). Số thí sinh làm được bài này không nhiều.

**Thí dụ 7 (Lớp 8 – Đề dự bị).** Cho dãy số $x_1 = \dfrac{1}{2};\; x_{n+1} = \dfrac{x_n^3 + 1}{3}$ với mọi $n \ge 1$.
a) Hãy lập quy trình bấm phím để tính $x_{n+1}$.
b) Tính $x_{30}; x_{31}; x_{32}$.

Bài toán yêu cầu xây dựng một *quá trình lặp* trên máy tính bỏ túi. Quá trình lặp thường xuyên có mặt trong các chương trình tính toán cũng như trong lập trình để giải quyết các bài toán trên máy tính. Nó đặc biệt được sử dụng nhiều trong các bài toán giải phương trình, tìm giới hạn, tìm giao điểm của hai đường cong,... Dãy lặp như sau:

Khai báo `1 [a b/c] 2` và lặp lại dãy phím: `[SHIFT] [x^y] 3 [+] 1 [=] [÷] 3 [=]`.
Sau 10 bước ta đi đến $x_n = x_{n+1} = \dots = 0{,}347296255$.

Nếu nhìn từ góc độ phương trình, đây chính là quá trình lặp tìm nghiệm gần đúng $x \approx 0{,}347296255$ (chính xác đến 10 chữ số thập phân) của phương trình $x^3 - 3x + 1 = 0$. Phương trình này không giải được bằng các biến đổi đại số. Nếu dùng công thức Cardano thì cũng chỉ tìm được nghiệm gần đúng qua các biểu thức chứa căn cồng kềnh. Thí dụ này (và các bài tập khác về thực hiện phương pháp lặp trên máy tính bỏ túi) minh họa khá rõ nét ưu điểm của phương pháp lặp và các phương pháp giải gần đúng phương trình nhờ máy tính điện tử bỏ túi.

Máy tính bỏ túi cũng cho phép học sinh thấy rõ hơn mối quan hệ giữa các kiến thức toán học có vẻ khác biệt nhau cũng như các giá trị ứng dụng thực tiễn của chúng.

**Thí dụ 8 (Lớp 6, 7, 8).** Lập quy trình tính giá trị của liên phân số $M$ và tính $\pi - M$:
$$M = 3 + \frac{1}{7 + \dfrac{1}{15 + \dfrac{1}{1 + \dfrac{1}{292}}}}.$$

Quy trình:
`1 [a b/c] 292 [+] 1 [=] [÷] [÷] 1 [=] [+] 15 [=] [÷] [÷] 1 [=] [+] 7 [=] [÷] [÷] 1 [=] [+] 3 [=]` $\to 3{,}141592653$ `[-] [π] [=]` $\to -0{,}000000001$.

Điều thú vị là: Liên phân số trên biểu diễn số $\pi$ chính xác đến 9 chữ số thập phân: $\pi - M = 0{,}000000001$.

## Dạng 5. Vui với máy tính. Máy tính và các bài toán thực tế

Vì đây là kỳ thi nghiêng về ngoại khóa, cho nên cần có những bài thi mang tính thực tế và vui, nhưng vẫn có thể chứa nhiều kiến thức toán học bổ ích.

**Thí dụ 9 (Lớp 6, 7, 8).** Hãy viết quy trình bấm phím biểu diễn các số $23;\; 8;\; 2001$ (23.8.2001 là ngày thi) chỉ bằng các số $2$ và các phím `[+]`, `[-]`, `[÷]`, `[=]`.

**Thí dụ 10 (Lớp 6, 7, 8 – Đề dự bị).** Hãy dùng đúng *năm phím chữ số 2* và các phím `[+]`, `[-]`, `[×]`, `[÷]`, `[(]`, `[)]`, `[=]` để được kết quả là các số từ $1$ đến $10$.

## Đôi điều kết luận

Một số bài trên đây trong số các đề thi của kỳ thi khu vực "Giải toán trên máy tính Casio" lần thứ nhất cho thấy, máy tính bỏ túi không chỉ là một công cụ đắc lực trợ giúp tính toán (các dạng toán 1 và 2), mà còn là công cụ hữu hiệu trong mở rộng kiến thức toán học (số Fibonacci, liên phân số, số thập phân vô hạn tuần hoàn, phương pháp lặp,...) cũng như hình thành các tố chất của một kỹ sư tương lai trong thời đại thông tin (tư duy thuật toán, các quy trình và thao tác nghiêm ngặt trong tính toán, các khái niệm về trao đổi thông tin vào – ra,...). Hy vọng rằng các kỳ thi tương tự sẽ được tổ chức thường xuyên hơn, góp phần nâng cao chất lượng học tập và đa dạng hóa các hoạt động ngoại khóa toán học trong nhà trường.
