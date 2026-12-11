---
layout: thtt_article
title: "Phương pháp tương tự hóa và tổng quát hóa"
slug: "12-phuong-phap-tuong-tu-hoa-va-tong-quat-hoa"
section: "Diễn đàn dạy học toán"
author: "Phan Doãn Thoại (NXB Giáo dục)"
issue: 318
month: "12"
year: 2003
magazine_pages: "21"
pages: "21"
lang: vi
permalink: /thtt/318/12-phuong-phap-tuong-tu-hoa-va-tong-quat-hoa/
---

Từ một bài toán hay ta có thể đề xuất một bài toán với nội dung tương tự hoặc giải bằng một phương pháp tương tự, một cách làm như thế được gọi là *phương pháp tương tự hóa*.

Ta cũng có thể từ một bài toán trong trường hợp riêng mà dẫn tới một bài toán chung cho nhiều trường hợp, một cách làm như thế gọi là *phương pháp tổng quát hóa*.

Tương tự hóa và tổng quát hóa được các nhà toán học thường xuyên sử dụng, nhờ đó mà chúng ta có được một nền toán học đồ sộ và phong phú. Trong bài này, chúng ta sẽ bắt đầu từ một bài toán lí thú của Đi-ô-phăng và bằng phương pháp tương tự hóa, tổng quát hóa dẫn tới một số bài toán của Phéc-ma và Ơ-le. Tiếp theo là những bài toán mới xuất hiện và những bài toán mà bạn đọc tự đề xuất.

### 1. Từ bài toán của Đi-ô-phăng

Đi-ô-phăng, nhà toán học Hi-lạp (thế kỉ III), đã viết nhiều sách về số học. Trong sách *Số học* quyển thứ tư của ông, có bài toán sau:

**Bài toán 1.** *Tìm bốn số hữu tỉ sao cho tích của hai số bất kì trong chúng cộng thêm với $1$ là bình phương một số hữu tỉ.*

Đi-ô-phăng đã giải bài toán đó như sau.

Gọi $a_1, a_2, a_3, a_4$ là bốn số (hữu tỉ) phải tìm. Ta đặt $a_1 a_2 + 1 = (x + 1)^2$ khi đó ta có
$$a_1 a_2 = (x + 1)^2 - 1 = x(x + 2).$$
Ta chọn $a_1 = x$, $a_2 = x + 2$.

Bằng cách chọn $a_1 a_3 + 1 = (2x + 1)^2$ ta được $a_1 a_3 = x(4x + 4)$ và chú ý rằng $a_1 = x$, ta suy ra $a_3 = 4x + 4$.

Ta lại chọn $a_1 a_4 + 1 = (3x + 1)^2$ và chú ý rằng $a_1 = x$, ta suy ra $a_4 = 9x + 6$.

Vì
$$a_2 a_3 + 1 = 4x^2 + 12x + 9 = (2x + 3)^2,$$
$$a_3 a_4 + 1 = 36x^2 + 60x + 25 = (6x + 5)^2$$
nên vấn đề còn lại là tìm $x$ sao cho
$$a_2 a_4 + 1 = 9x^2 + 24x + 13$$
là bình phương của một số hữu tỉ. Để làm điều đó ta đặt $9x^2 + 24x + 13 = (3x - 4)^2$, và sau khi giải phương trình này ta được $x = \dfrac{1}{16}$. Vậy bốn số cần tìm là
$$a_1 = \frac{1}{16}, \quad a_2 = \frac{33}{16}, \quad a_3 = \frac{68}{16}, \quad a_4 = \frac{105}{16}.$$

*Nhận xét.* Trong phép giải trên ta đã chọn các bình phương lần lượt là $(x + 1)^2$, $(2x + 1)^2$, $(3x + 1)^2$ và cuối cùng lại chọn $x$ sao cho $a_2 a_4 + 1 = (3x - 4)^2$. Có vẻ như phép chọn này không phải là duy nhất? Bạn đọc có cách chọn khác hay không?

### 2. Đến bài toán tương tự của Phéc-ma

Phéc-ma, nhà toán học người Pháp (1601–1665), tác giả của nhiều định lí số học nổi tiếng. Khi nghiên cứu bài toán của Đi-ô-phăng, Phéc-ma đã đề xuất một bài toán tương tự như sau:

**Bài toán 2.** *Tìm bốn số nguyên sao cho tích của hai số bất kì trong chúng cộng thêm với $1$ là một số chính phương.*

Lời giải xin được trao đổi với các bạn trong số báo sau. Cũng như trên ta muốn tìm hiểu xem bốn số đó có tồn tại không? Nếu tồn tại thì có là duy nhất không?

Bạn đọc có đề xuất gì về một bài toán tổng quát hơn hai bài toán đã nêu? Mong rằng sẽ có nhiều ý kiến trao đổi bởi tác giả nghĩ rằng chúng ta mới khởi đầu một vấn đề mà trong số báo sau sẽ trình bày tiếp.
