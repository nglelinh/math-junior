---
layout: thtt_article
title: "Mở rộng bài thi toán quốc tế 1992"
slug: "07-mo-rong-bai-thi-toan-quoc-te-1992"
section: "Học sinh tìm tòi"
author: "Nguyễn Tuấn Hải (Hà Nam)"
issue: 241
month: "07"
year: 1997
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/241/07-mo-rong-bai-thi-toan-quoc-te-1992/
---

Trong kì thi vô địch toán quốc tế Matxcơva 1992 có bài toán: *"Cho 9 điểm trong không gian trong đó không có 4 điểm nào đồng phẳng. Các điểm được nối với nhau bằng các đoạn thẳng. Tìm số đoạn thẳng ít nhất sao cho với mọi cách tô các đoạn thẳng đó bằng 2 màu luôn luôn tồn tại các tam giác có 3 cạnh cùng màu."* Trong số báo Toán học và Tuổi trẻ 6 – 1992, Giáo sư Hoàng Chúng đã có bài viết về bài toán này cùng gợi mở của nó. Bài báo này xin được giới thiệu kết quả khái quát của bài toán trên.

### Trường hợp 2 màu

Ta hãy thay 9 điểm bởi $n$ điểm tổng quát ($n \ge 6$) và phải tìm $f(n)$ — số nhỏ nhất các đoạn thẳng để cho với mọi cách tô $f(n)$ đoạn đó bằng 2 màu xanh và đỏ ta đều tìm được một tam giác có 3 cạnh cùng màu. Ta chứng minh:
$$f(n) = \frac{n^2 - 3n + 12}{2}.$$

Trước tiên, với $n = 6$, $f(6) = 15$, ta đã tô màu tất cả các đoạn tạo thành 6 điểm đó. Xét điểm $A_1$ là đầu mút của 5 cạnh khác nên có ít nhất 3 cạnh cùng màu $A_1A_2, A_1A_3, A_1A_4$. Nếu 1 cạnh của $\triangle A_2A_3A_4$ cùng màu với 3 đoạn đó thì suy ra điều phải chứng minh, nếu không $\triangle A_2A_3A_4$ là tam giác thỏa mãn.

Với $n$ điểm ta tô màu cho $f(n) = \dfrac{n^2 - 3n + 12}{2}$ đoạn thẳng, còn lại:
$$\frac{n(n - 1)}{2} - \frac{n^2 - 3n + 12}{2} = n - 6$$
đoạn không được tô màu. Loại bỏ ở mỗi đoạn không được tô màu một đầu mút, ta còn lại ít nhất $n - (n - 6) = 6$ điểm mà tất cả các cạnh tạo thành giữa chúng đều được tô màu. Và theo trên tồn tại 1 tam giác có 3 cạnh cùng màu.

Ta chỉ ra cách tô bằng 2 màu cho $f(n) - 1$ đoạn thẳng mà ở đó không có một tam giác nào có 3 cạnh cùng màu. Ta sẽ xây dựng cách tô màu đó bằng quy nạp theo $n$. Cách tô màu sau đây với $n = 6, 7$ thỏa mãn:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-16-to-mau-6-diem.svg' | relative_url }}" alt="Cách tô 2 màu 14 đoạn thẳng trên 6 điểm không tạo tam giác cùng màu">
  <figcaption>Hình 1 — Cách tô 2 màu cho $n = 6$ với $f(6) - 1 = 14$ đoạn (nét liền và nét đứt)</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/241/figures/fig-17-to-mau-7-diem.svg' | relative_url }}" alt="Cách tô 2 màu 19 đoạn thẳng trên 7 điểm không tạo tam giác cùng màu">
  <figcaption>Hình 2 — Cách tô 2 màu cho $n = 7$ với $f(7) - 1 = 19$ đoạn (nét liền và nét đứt)</figcaption>
</figure>

Với khẳng định đúng được với $n$ điểm, ta xây dựng cách tô màu cho $(n + 1)$ điểm như sau: chọn điểm $A_i$ nào đó ($i \in \{1, 2, \dots, n\}$) mà nó nối với $n - 1$ điểm khác trong hệ $n$ điểm. Ta không tô màu đoạn $A_{n+1}A_i$, còn đoạn $A_{n+1}A_j$ ($j \ne i$) được tô cùng màu với $A_iA_j$. Khi đó trong hệ $(n + 1)$ điểm, số đoạn thẳng được tô màu là:
$$\left(\frac{n(n - 1)}{2} - (n - 5)\right) + (n - 1) = f(n + 1) - 1$$
mà không có tam giác nào có 3 cạnh cùng màu. Khẳng định được chứng minh hoàn toàn.

### Mở rộng cho $m$ màu

Tiếp theo ta sẽ mở rộng khẳng định khi dùng $m$ màu để tô các đoạn thẳng. Trước hết ta kí hiệu $U_m$ là số điểm ít nhất sao cho với mọi cách tô tất cả các đoạn thẳng nối 2 điểm trong chúng bằng $m$ màu luôn tồn tại một tam giác cùng màu. Bằng quy nạp theo $m$ ta sẽ có:
$$U_m = m(U_{m-1} - 1) + 2 \qquad (*)$$
và $U_1 = 3$, $U_2 = 6$ (Bạn đọc có thể tìm được $(*)$ trong bài báo *"Bài toán Ramxay"* của tác giả Lê Thống Nhất trên báo Toán học và Tuổi trẻ năm 1982).

Cũng từ $(*)$, bằng quy nạp theo $m$ ta được:
$$U_m = m!\left(\frac{1}{2!} + \frac{1}{3!} + \dots + \frac{1}{(m - 1)!} + \frac{2}{m!} + 2\right).$$

Bây giờ ta sẽ chứng minh rằng với $n$ điểm ($n \ge U_m$) và dùng $m$ màu để tô thì số các đoạn thẳng ít nhất để cho với mọi cách tô chúng bằng $m$ màu đều tồn tại 1 tam giác cùng màu là:
$$f(n) = \frac{n^2 - 3n + 2U_m}{2}.$$

Thật vậy, bài toán đúng với $n = U_m$ (với $n < U_m$ bài toán không có lời giải). Còn trong trường hợp tổng quát ($n > U_m$), ta tô màu cho $f(n)$ đoạn, còn lại:
$$\frac{n(n - 1)}{2} - f(n) = n - U_m$$
đoạn không được tô màu. Loại bỏ $(n - U_m)$ điểm là đầu mút của 1 trong $n - U_m$ đoạn đó, ta được $n - (n - U_m) = U_m$ điểm mà tất cả các đoạn thẳng nối 2 điểm của chúng đều được tô màu. Theo trên tồn tại một tam giác có 3 cạnh cùng màu. Phép xây dựng cách tô màu cho $f(n) - 1$ đoạn thẳng cũng tương tự như cách xây dựng của phép tô 2 màu đã trình bày ở trên.

Tóm lại, số ít nhất các đoạn thẳng cần tô bằng $m$ màu là:
$$f(n) = \frac{n(n - 3)}{2} + m!\left(\frac{1}{2!} + \frac{1}{3!} + \dots + \frac{1}{(m - 1)!} + \frac{2}{m!} + 2\right).$$

Bạn đọc thân mến! Trên đây là kết quả tổng quát của 1 bài toán khó. Tôi đã rất vui khi tìm ra kết quả này. Các bạn hãy suy nghĩ cho trường hợp tồn tại một đa giác $s$ cạnh cùng màu. Cuối cùng các bạn hãy thử chứng minh rằng trong trường hợp $m = 1$ thì $f(n) = \left[\dfrac{n^2}{4}\right] + 1$.
