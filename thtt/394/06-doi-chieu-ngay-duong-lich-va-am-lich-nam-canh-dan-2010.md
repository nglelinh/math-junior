---
layout: thtt_article
title: "Đối chiếu ngày Dương lịch và Âm lịch năm Canh Dần 2010"
slug: "06-doi-chieu-ngay-duong-lich-va-am-lich-nam-canh-dan-2010"
section: "Toán học & đời sống"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 394
month: "04"
year: 2010
magazine_pages: "9–10, 13"
pages: "9–10, 13"
lang: vi
permalink: /thtt/394/06-doi-chieu-ngay-duong-lich-va-am-lich-nam-canh-dan-2010/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/photos/header-doi-song.webp' | relative_url }}" alt="Toán học và Đời sống">
</figure>

Để đối chiếu ngày Dương lịch (DL) với ngày Âm lịch (AL) và ngày tháng Can Chi trong một năm người ta thường lập bảng ghi đủ $365$ ngày DL cùng với ngày AL và ngày Can Chi tương ứng, nhưng ta có thể làm được điều đó cho năm Canh Dần 2010 nhờ sử dụng các bảng trong bài viết này cùng với vài phép tính cộng trừ đơn giản. Trong bài này các năm Kỷ Sửu, Canh Dần, Tân Mão được viết tắt là KS, CD, TM.

Người ta ghép $10$ Can và $12$ Chi với nhau thành hệ đếm Can Chi để ghi ngày, tháng, năm. Hệ đếm này gồm tất cả $60$ tên Can Chi được ghi trong Bảng 1 (nếu quá $60$ thì đếm lại từ đầu), mỗi tên Can Chi cho ứng với một mã số $m \; (1 \le m \le 60)$.

#### Bảng 1. Mã số của hệ Can Chi

| 1–10 | 11–20 | 21–30 | 31–40 | 41–50 | 51–60 |
|---|---|---|---|---|---|
| 1. Giáp Tý | 11. Giáp Tuất | 21. Giáp Thân | 31. Giáp Ngọ | 41. Giáp Thìn | 51. Giáp Dần |
| 2. Ất Sửu | 12. Ất Hợi | 22. Ất Dậu | 32. Ất Mùi | 42. Ất Tỵ | 52. Ất Mão |
| 3. Bính Dần | 13. Bính Tý | 23. Bính Tuất | 33. Bính Thân | 43. Bính Ngọ | 53. Bính Thìn |
| 4. Đinh Mão | 14. Đinh Sửu | 24. Đinh Hợi | 34. Đinh Dậu | 44. Đinh Mùi | 54. Đinh Tỵ |
| 5. Mậu Thìn | 15. Mậu Dần | 25. Mậu Tý | 35. Mậu Tuất | 45. Mậu Thân | 55. Mậu Ngọ |
| 6. Kỷ Tỵ | 16. Kỷ Mão | 26. Kỷ Sửu | 36. Kỷ Hợi | 46. Kỷ Dậu | 56. Kỷ Mùi |
| 7. Canh Ngọ | 17. Canh Thìn | 27. Canh Dần | 37. Canh Tý | 47. Canh Tuất | 57. Canh Thân |
| 8. Tân Mùi | 18. Tân Tỵ | 28. Tân Mão | 38. Tân Sửu | 48. Tân Hợi | 58. Tân Dậu |
| 9. Nhâm Thân | 19. Nhâm Ngọ | 29. Nhâm Thìn | 39. Nhâm Dần | 49. Nhâm Tý | 59. Nhâm Tuất |
| 10. Quý Dậu | 20. Quý Mùi | 30. Quý Tỵ | 40. Quý Mão | 50. Quý Sửu | 60. Quý Hợi |

### 1. Tìm tháng Can Chi theo tháng Âm lịch năm Canh Dần

Công thức liên hệ giữa tháng Can Chi mã số $t_c$ với tháng $t_a$ (AL) năm Canh Dần là

$$t_c = t_a + 14 \qquad (1)$$

Do $1 \le t_a \le 12$ nên $15 \le t_c \le 26$.

**★ Thí dụ 1.** *Trong năm Canh Dần tên Can Chi của tháng 4 AL là gì? Tháng mấy AL là tháng Mậu Tý?*

*Giải đáp.* • $t_a = 4$, từ $(1)$ có $t_c = 4 + 14 = 18$. Mã số $18$ (theo Bảng 1) ứng với Tân Tỵ. Vậy tháng 4 năm Canh Dần là tháng Tân Tỵ. • Tháng Mậu Tý có mã số $t_c = 25$, từ $(1)$ có $25 = t_a + 14 \Rightarrow t_a = 11$, đó là tháng 11 (AL) năm Canh Dần.

### 2. Tìm ngày Can Chi theo ngày Âm lịch

Công thức liên hệ giữa ngày Can Chi mã số $m$ với ngày âm lịch $a \; (1 \le a \le 30)$ tháng $t_a$ (AL) là

$$m = a + x_{t_a - 1} - 60k \qquad (2)$$

trong đó $x_{t_a}$ là mã số của tháng $t_a$ (AL) và cũng là mã số Can Chi của ngày cùng hàng ghi trong Bảng 2 (nếu $t_a = 1$ thì lấy $t_a - 1$ là $12$ của năm trước đó), còn $k$ lấy giá trị $0$ hoặc $1$ sao cho $1 \le m \le 60$.

Chú ý rằng $x_{t_a + 1} = a_0 + x_{t_a} - 60k$ với $k \in \{0, 1\}$ sao cho $1 \le x_{t_a+1} \le 60$.

#### Bảng 2. Mã số của tháng AL

| $a_0 / t_a$ | $x_{t_a}$ | $d / t_d$ |
|---|---:|---|
| 30/11 KS | 1 | 14/1/2010 |
| 30/12 KS | 31 | 13/2 |
| 30/1 CD | 1 | 15/3 |
| 29/2 | 30 | 13/4 |
| 30/3 | 60 | 13/5 |
| 29/4 | 29 | 11/6 |
| 30/5 | 59 | 11/7 |
| 29/6 | 28 | 9/8 |
| 29/7 | 57 | 7/9 |
| 30/8 | 27 | 7/10 |
| 29/9 | 56 | 5/11 |
| 30/10 | 26 | 5/12/2010 |
| 29/11 | 55 | 3/1/2011 |
| 30/12 CD | 25 | 2/2 |
| 30/1 TM | 55 | 4/3 |

**★ Thí dụ 2.** *Tên Can Chi của ngày 23/5 (AL) năm Canh Dần là gì?*

*Giải đáp.* $a = 23, \; t_a = 5, \; x_4 = 29$ (theo Bảng 2). Từ $(2)$ có $m = 23 + 29 = 52$. Mã số $52$ (theo Bảng 1) ứng với Ất Mão. Vậy ngày 23/5 (AL) Canh Dần là ngày Ất Mão.

### 3. Tìm ngày Can Chi theo ngày Dương lịch

Công thức liên hệ giữa ngày Can Chi mã số $m$ với ngày dương lịch $d \; (1 \le d \le 31)$ tháng $t_d$ (DL) là

$$m = d + y_{t_d - 1} - 60k \qquad (3)$$

trong đó $y_{t_d}$ là mã số của tháng $t_d$ (DL) ghi trong Bảng 3 (nếu $t_d = 1$ thì lấy $t_d - 1$ là $12$ của năm trước đó), còn $k \in \{0, 1\}$ sao cho $1 \le m \le 60$. Chú ý $y_{t_d+1} = d_0 + y_{t_d} - 60k$.

#### Bảng 3. Mã số của tháng DL

| $d_0 / t_d$ | $y_{t_d}$ | $a / t_a$ |
|---|---:|---|
| 31/12/2009 | 47 | 16/11 KS |
| 31/1/2010 | 18 | 17/12 KS |
| 28/2 | 46 | 15/1 CD |
| 31/3 | 17 | 16/2 |
| 30/4 | 47 | 17/3 |
| 31/5 | 18 | 18/4 |
| 30/6 | 48 | 19/5 |
| 31/7 | 19 | 20/6 |
| 31/8 | 50 | 22/7 |
| 30/9 | 20 | 23/8 |
| 31/10 | 51 | 24/9 |
| 30/11 | 21 | 25/10 |
| 31/12/2010 | 52 | 26/11 |
| 31/1/2011 | 23 | 28/12 CD |
| 28/2/2011 | 51 | 26/1 TM |

**★ Thí dụ 3.** *Tên Can Chi của ngày 26/3/2010 là gì?*

*Giải đáp.* $d = 26, \; t_d = 3, \; y_2 = 46$ (theo Bảng 3). Từ $(3)$ có $m = 26 + 46 - 60 = 12$. Mã số $12$ ứng với Ất Hợi. Vậy ngày 26/3/2010 là ngày Ất Hợi.

### 4. Tìm ngày Dương lịch theo ngày Âm lịch

Công thức liên hệ giữa ngày âm lịch $a$ tháng $t_a$ và ngày dương lịch $d$ tháng $t_d$ là

$$a + x_{t_a - 1} = d + y_{t_d - 1} + 60k \qquad (4)$$

trong đó $k$ lấy giá trị $0$, hoặc $-1$, hoặc $1$ sao cho $1 \le a \le 30$ và $1 \le d \le 31$.

**★ Thí dụ 4.** *Ngày 23/1 (AL) năm Canh Dần là ngày mấy theo dương lịch?*

*Giải đáp.* $a = 23, \; t_a = 1$ nên lấy $t_a - 1$ là $12$ Kỷ Sửu, $x_{12}(\text{KS}) = 31$ (theo Bảng 2). Ngày 23/1 (AL) (xem Bảng 3) thuộc tháng 3/2010 nên $t_d = 3, \; y_2 = 46$. Từ $(4)$ có $d = 23 + 31 - 46 = 8$. Vậy ngày 23/1 (AL) Canh Dần là ngày 8/3/2010.

### 5. Tìm ngày Âm lịch theo ngày Dương lịch

**★ Thí dụ 5.** *Ngày 25/4/2010 là ngày mấy theo âm lịch?*

*Giải đáp.* $d = 25, \; t_d = 4, \; y_3 = 17$ (theo Bảng 3). Ngày 25/4/2010 (xem Bảng 2) thuộc tháng 3 (AL) nên $t_a = 3, \; x_2 = 30$ (theo Bảng 2). Từ $(4)$ có $a = 25 + 17 - 30 = 12$. Vậy ngày 25/4/2010 là ngày 12 tháng 3 (AL) Canh Dần.

Sử dụng các bảng và các hệ thức trên các bạn có thể lập trình cho máy tính để đối chiếu ngày dương lịch và ngày âm lịch, ngày Can Chi cho năm nay, đồng thời bằng cách tương tự lập bảng để đối chiếu ngày cho các năm khác.
