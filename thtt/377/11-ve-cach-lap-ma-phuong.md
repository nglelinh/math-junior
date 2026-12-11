---
layout: thtt_article
title: "Về cách lập ma phương (Tiếp theo kì trước)"
slug: "11-ve-cach-lap-ma-phuong"
section: "Từ kho tàng toán học"
author: "Trần Việt Hùng (Sở GD&ĐT Sóc Trăng)"
issue: 377
month: "11"
year: 2008
magazine_pages: "27–28"
pages: "27–28"
lang: vi
permalink: /thtt/377/11-ve-cach-lap-ma-phuong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/377/photos/banner-ktt.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng toán học">
</figure>

## Lập ma phương từ hai ma phương đã biết

Giả sử ta đã biết hai ma phương (MP) là $M_r = M_r(0 ; d)$ bậc $r$ gồm $r^2$ số $d, 2d, \dots, r^2 d$ và $M_s = M_s(0 ; d)$ bậc $s$ gồm $s^2$ số $d, 2d, \dots, s^2 d$. Chú ý rằng từ MP $M_n(a ; d)$ gồm $n^2$ số $a + d, a + 2d, \dots, a + n^2 d$ ta luôn tìm được MP $M_n(0 ; d)$ gồm $n^2$ số $d, 2d, \dots, n^2 d$ khi trong mỗi ô vuông nếu ghi số $k$ thì thay bằng số $k - a$, và ngược lại.

Từ các MP đã biết $M_r, M_s$ (với $r > 2, s > 2$) ta có thể lập được MP $M_{rs} = M_{rs}(0 ; d)$ gồm $r^2 s^2$ số $d, 2d, \dots, r^2 s^2 d$ theo các bước dưới đây. Để minh hoạ ta thực hiện lập MP $M_{12}(0 ; 1)$ từ các MP đã biết $M_4 = M_4(0 ; 1)$ (Hình 1) và $M_3 = M_3(0 ; 1)$ (Hình 2).

**Hình 1 — Ma phương $M_4(0 ; 1)$:**

| | | | |
| :---: | :---: | :---: | :---: |
| 16 | 2 | 3 | 13 |
| 5 | 11 | 10 | 8 |
| 9 | 7 | 6 | 12 |
| 4 | 14 | 15 | 1 |

**Hình 2 — Ma phương $M_3(0 ; 1)$:**

| | | |
| :---: | :---: | :---: |
| 4 | 9 | 2 |
| 3 | 5 | 7 |
| 8 | 1 | 6 |

### Bước 1. Tạo mẫu trên bảng hình vuông $r \times r$ ô

Ta chọn một MP trong hai MP đã biết làm MP cơ bản, chẳng hạn chọn MP $M_r$, rồi tạo mẫu trên bảng hình vuông $r \times r$ ô bằng cách sau: Trong mỗi ô vuông của MP $M_r$ nếu ghi số $t$ ($t$ lấy các giá trị $d, 2d, \dots, r^2 d$) thì ta thay $t$ bởi kí hiệu $M_s\left(\left(\dfrac{t}{d} - 1\right)s^2 d ; d\right)$.

Trên Hình 3 trong mỗi ô vuông của MP cơ bản $M_4(0 ; 1)$ ta đã thay số $t$ với các giá trị $t$ bằng $1, 2, \dots, 16$ bởi kí hiệu $M_3((t - 1) \cdot 9 ; 1)$.

**Hình 3 — Bảng tạo mẫu ứng với MP cơ bản $M_4$:**

| | | | |
| :---: | :---: | :---: | :---: |
| $M_3(15\cdot 9 ; 1)$ | $M_3(1\cdot 9 ; 1)$ | $M_3(2\cdot 9 ; 1)$ | $M_3(12\cdot 9 ; 1)$ |
| $M_3(4\cdot 9 ; 1)$ | $M_3(10\cdot 9 ; 1)$ | $M_3(9\cdot 9 ; 1)$ | $M_3(7\cdot 9 ; 1)$ |
| $M_3(8\cdot 9 ; 1)$ | $M_3(6\cdot 9 ; 1)$ | $M_3(5\cdot 9 ; 1)$ | $M_3(11\cdot 9 ; 1)$ |
| $M_3(3\cdot 9 ; 1)$ | $M_3(13\cdot 9 ; 1)$ | $M_3(14\cdot 9 ; 1)$ | $M_3(0 ; 1)$ |

### Bước 2. Điền số vào bảng hình vuông $rs \times rs$ ô

Vẽ bảng hình vuông $rs \times rs$ ô và chia thành $r^2$ hình vuông nhỏ kích thước $s \times s$ ô. Ta tính các MP $M_s\left(\left(\dfrac{t}{d} - 1\right)s^2 d ; d\right)$ với $\dfrac{t}{d}$ chạy từ $1$ đến $r^2$ bằng cách cộng $\left(\dfrac{t}{d} - 1\right)s^2 d$ vào mỗi số trong các ô vuông của MP $M_s(0 ; d)$ đã biết. Sau đó viết các MP $M_s\left(\left(\dfrac{t}{d} - 1\right)s^2 d ; d\right)$ vào các hình vuông nhỏ kích thước $s \times s$ ô trong bảng hình vuông $rs \times rs$ ô sao cho MP đó nằm ở vị trí tương ứng trong bảng tạo mẫu; ta nhận được bảng hình vuông $rs \times rs$ số. Việc chứng minh bảng số nhận được là một ma phương chỉ là sự khái quát hóa của chứng minh cho trường hợp $rs = 4 \cdot 3 = 12$ như dưới đây.

**Hình 4 — Ma phương bậc $12$ ($M_{12}(0 ; 1)$):**

| | | | | | | | | | | | |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 139 | 144 | 137 | 13 | 18 | 11 | 22 | 27 | 20 | 112 | 117 | 110 |
| 138 | 140 | 142 | 12 | 14 | 16 | 21 | 23 | 25 | 111 | 113 | 115 |
| 143 | 136 | 141 | 17 | 10 | 15 | 26 | 19 | 24 | 116 | 109 | 114 |
| 40 | 45 | 38 | 94 | 99 | 92 | 85 | 90 | 83 | 67 | 72 | 65 |
| 39 | 41 | 43 | 93 | 95 | 97 | 84 | 86 | 88 | 66 | 68 | 70 |
| 44 | 37 | 42 | 98 | 91 | 96 | 89 | 82 | 87 | 71 | 64 | 69 |
| 76 | 81 | 74 | 58 | 63 | 56 | 49 | 54 | 47 | 103 | 108 | 101 |
| 75 | 77 | 79 | 57 | 59 | 61 | 48 | 50 | 52 | 102 | 104 | 106 |
| 80 | 73 | 78 | 62 | 55 | 60 | 53 | 46 | 51 | 107 | 100 | 105 |
| 31 | 36 | 29 | 121 | 126 | 119 | 130 | 135 | 128 | 4 | 9 | 2 |
| 30 | 32 | 34 | 120 | 122 | 124 | 129 | 131 | 133 | 3 | 5 | 7 |
| 35 | 28 | 33 | 125 | 118 | 123 | 134 | 127 | 132 | 8 | 1 | 6 |

Trên Hình 4 ta đã điền các MP $M_3((t - 1)\cdot 9 ; 1)$ với $t$ bằng $1, 2, \dots, 16$ vào các vị trí tương ứng trong bảng tạo mẫu ứng với MP cơ bản $M_4$ ở Hình 3, ta được bảng hình vuông $12 \times 12$ ô. Ta sẽ chỉ ra rằng bảng số lập được là một ma phương bậc $12$. Giả sử trong MP $M_4$ các số hạng ở một hàng (hoặc một cột) là $t_1, t_2, t_3, t_4$ thì hằng số của MP $M_4$ bằng
$$t_1 + t_2 + t_3 + t_4 = S_4 = \frac{4 \cdot (4^2 + 1)}{2} = 34.$$

Ba số ở mỗi hàng (hoặc mỗi cột) của MP $M_3$ có tổng bằng hằng số $S_3 = \dfrac{3(3^2 + 1)}{2} = 15$. Từ đó tổng các số ở mỗi hàng (hoặc mỗi cột) của bảng hình vuông $12 \times 12$ ô vừa được lập bằng
$$(t_1 + t_2 + t_3 + t_4 - 4) \cdot 3 \cdot 9 + 4 \cdot 15 = 870,$$
nghĩa là bằng hằng số $S_{12} = \dfrac{12 \cdot (12^2 + 1)}{2} = 870$ của MP $M_{12}(0 ; 1)$.

Vậy bảng số hình vuông $12 \times 12$ ô vừa được lập là một ma phương.

**Chú ý.**
1. Nếu chọn $M_s$ làm MP cơ bản thì cùng với MP $M_r$ đã biết ta lập được MP $M_{sr}$.
2. Các MP có bậc $2k$ với $k$ là số nguyên tố thì không lập được theo cách trên vì không có MP bậc $2$, nhưng tìm được theo cách lập MP bậc chẵn (đã đăng trong kì trước).
