---
layout: thtt_article
title: "Phân số gần đúng tốt nhất với việc tính lịch"
slug: "11-phan-so-gan-dung-tot-nhat-voi-viec-tinh-lich"
section: "Toán học và Đời sống"
author: "Việt Hải (Hà Nội)"
issue: 451
month: "01"
year: 2015
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/451/11-phan-so-gan-dung-tot-nhat-voi-viec-tinh-lich/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/451/photos/header-doisong.webp' | relative_url }}" alt="Toán học và Đời sống">
</figure>

*Trong thực tiễn nhiều khi phải tìm những phân số gần bằng một số vô tỉ, hơn nữa cần chọn những phân số với mẫu số hoặc tử số nằm trong khoảng nào đó sao cho phân số được chọn có sai số khá nhỏ so với số vô tỉ. Điều đó dẫn đến khái niệm phân số gần đúng tốt nhất, viết tắt là PSGĐTN. Quy ước rằng khi viết phân số thì tử số và mẫu số đều là số nguyên, mẫu số dương.*

## 1. Phân số gần đúng tốt nhất

**Định nghĩa.**
1) Ta gọi khoảng cách giữa số vô tỉ $\alpha$ với phân số $\dfrac{a}{b}$ trên trục số là *sai số tuyệt đối* của $\dfrac{a}{b}$ đối với $\alpha$ và kí hiệu là $\Delta(a/b) = \left|\alpha - \dfrac{a}{b}\right|$. Người ta thường lấy *sai số làm tròn* $\underline{\Delta}(a/b)$ là số hữu tỉ lớn hơn một chút (thường giữ lại hai chữ số có nghĩa) so với sai số tuyệt đối $\Delta(a/b)$. Chẳng hạn, với số $\pi = 3{,}141592\dots$ thì $\Delta(22/7) = \Delta(3{,}142857\dots) = 0{,}001265\dots < \underline{\Delta}(22/7) = 0{,}0013$.
2) Ta gọi phân số $\dfrac{a}{b}$ *kề trước* $\dfrac{c}{d}$ nếu $bc - ad = 1$ (lúc đó $\dfrac{c}{d} - \dfrac{a}{b} = \dfrac{bc - ad}{bd} = \dfrac{1}{bd}$), gọi phân số $\dfrac{a}{b}$ *kề sau* $\dfrac{c}{d}$ nếu $bc - ad = -1$, gọi $\dfrac{c}{d}$ và $\dfrac{a}{b}$ *kề nhau* nếu xảy ra một trong hai điều trên.
3) Ta gọi *phân số trung bình* của hai phân số $\dfrac{a}{b}$ và $\dfrac{c}{d}$ là phân số $\dfrac{a + c}{b + d}$.
4) Phân số $\dfrac{a}{b}$ được gọi là *phân số gần đúng tốt nhất* đối với số vô tỉ $\alpha$ nếu với phân số $\dfrac{x}{y}$ bất kì mà thỏa mãn $\left|\alpha - \dfrac{x}{y}\right| < \left|\alpha - \dfrac{a}{b}\right|$, tức là $\Delta(x/y) < \Delta(a/b)$, thì phải có $y > b$. Nói cách khác $\dfrac{a}{b}$ là phân số gần đúng tốt nhất đối với số vô tỉ $\alpha$ khi và chỉ khi không có phân số nào với mẫu số nhỏ hơn $b$ mà khoảng cách trên trục số từ phân số đó đến $\alpha$ nhỏ hơn khoảng cách từ $\dfrac{a}{b}$ đến $\alpha$.

**Định lí 1.**
1) Giả sử $\dfrac{a}{b} < \dfrac{c}{d}$ thì $\dfrac{a}{b} < \dfrac{a + c}{b + d} < \dfrac{c}{d}$.
2) Giả sử $\dfrac{a}{b}$ kề trước $\dfrac{c}{d}$ thì $\dfrac{a}{b}$ kề trước $\dfrac{a + c}{b + d}$ và $\dfrac{a + c}{b + d}$ kề trước $\dfrac{c}{d}$.

**Định lí 2.** Xét số vô tỉ $\alpha$. Nếu tìm được phân số $\dfrac{a}{b}$ kề trước $\dfrac{c}{d}$ mà $\dfrac{a}{b} < \alpha < \dfrac{c}{d}$, thì:
1) Ít nhất một trong hai phân số trên là PSGĐTN đối với $\alpha$ và bất kì phân số nào khác chúng với mẫu số $y$ mà $\max\{b, d\} < y < b + d$ đều không phải là PSGĐTN đối với $\alpha$.
2) $\left|\alpha - \dfrac{a}{b}\right| < \dfrac{1}{bd}$, $\left|\alpha - \dfrac{c}{d}\right| < \dfrac{1}{bd}$.

Có hai cách tìm các PSGĐTN đối với số vô tỉ $\alpha$ là xây dựng *dãy phân số Farey* (Pha-rây — lấy tên nhà địa chất học người Anh John Farey 1766–1826, một trong những người đầu tiên và độc lập với Haros đã nghiên cứu dãy phân số đó), hoặc xây dựng liên phân số (phân số liên tục) biểu thị gần đúng số vô tỉ. Trong bài này chỉ giới thiệu *dãy phân số Farey*, khi đó thay cho việc xét số vô tỉ $\beta = a + \alpha$ với $0 < \alpha < 1$ còn $a$ là số nguyên thì ta chỉ xét phân số gần đúng của $\alpha$, sau đó cộng thêm số nguyên $a$.

## 2. Dãy phân số Farey

**Định nghĩa.** Tập hợp các phân số tối giản $\dfrac{a}{b}$ thỏa mãn $1 \le b \le n$, $0 \le \dfrac{a}{b} \le 1$ và sắp xếp theo thứ tự tăng dần được gọi là *dãy phân số Farey cấp $n$* ($n > 1$), kí hiệu là $F_n$. Thí dụ:

$$F_3 = \left\{\frac{0}{1}, \frac{1}{3}, \frac{1}{2}, \frac{2}{3}, \frac{1}{1}\right\}; \qquad F_4 = \left\{\frac{0}{1}, \frac{1}{4}, \frac{1}{3}, \frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \frac{1}{1}\right\}; \qquad F_n = \left\{\frac{0}{1}, \frac{1}{n}, \dots, \frac{1}{2}, \dots, \frac{n - 1}{n}, \frac{1}{1}\right\}.$$

**Định lí 3.** Giả sử $\dfrac{a}{b}$ là một phân số của dãy phân số Farey $F_n$ cấp $n$ ($1 \le b \le n$), chọn số $d$ sao cho $n - b < d \le n$ và $ad + 1$ chia hết cho $b$, chọn số $c$ sao cho $bc = ad + 1$ thì $\dfrac{c}{d}$ là phân số tiếp ngay sau $\dfrac{a}{b}$ trong dãy phân số $F_n$.

**Định lí 4.** Nếu phân số $\dfrac{a}{b}$ kề trước $\dfrac{c}{d}$ thuộc dãy $F_n$ thì:
1) $(b, d) = 1$; $b + d > n$; $bc - ad = 1$;
2) $\dfrac{a}{b}$, $\dfrac{a + c}{b + d}$ và $\dfrac{c}{d}$ là ba phân số kề nhau liên tiếp theo thứ tự thuộc dãy $F_{b + d}$.

**Thí dụ.** *Cho số vô tỉ $\alpha = 0{,}875133\dots$ Tìm dãy phân số Farey $F_n$ đối với $\alpha$ có mẫu số lớn hơn $2$ và nhỏ hơn $50$, rồi tìm các PSGĐTN đối với $\alpha$ trong dãy số đó.*

*Lời giải.* Với $n = 3$ thì $\dfrac{2}{3} \approx 0{,}67 < \alpha < \dfrac{1}{1}$; với $n = 4$ thì $\dfrac{3}{4} = 0{,}75 < \alpha < \dfrac{1}{1}$; với $n = 5$ thì $\dfrac{4}{5} = 0{,}8 < \alpha < \dfrac{1}{1}$; với $n = 6$ thì $\dfrac{5}{6} \approx 0{,}84 < \alpha < \dfrac{1}{1}$; với $n = 7$ thì $\dfrac{6}{7} \approx 0{,}86 < \alpha < \dfrac{1}{1}$; với $n = 8$ thì $\dfrac{7}{8} = 0{,}875 < \alpha < \dfrac{1}{1}$; với $n = 9$ thì $\dfrac{7}{8} < \alpha < \dfrac{8}{9} \approx 0{,}888$; với $n = 17$ thì $\dfrac{7}{8} < \alpha < \dfrac{15}{17} \approx 0{,}8823$; với $n = 25$ thì $\dfrac{7}{8} < \alpha < \dfrac{22}{25} = 0{,}88$; với $n = 33$ thì $\dfrac{7}{8} < \alpha < \dfrac{29}{33} \approx 0{,}8787$; với $n = 41$ thì $\dfrac{7}{8} < \alpha < \dfrac{36}{41} \approx 0{,}8780$; với $n = 49$ thì $\dfrac{7}{8} < \alpha < \dfrac{43}{49} \approx 0{,}8775$. Phân số tiếp theo có mẫu số là $8 + 49 = 57$. Vậy dãy phân số Farey đối với $\alpha = 0{,}875133\dots$ có mẫu số tăng dần từ $3$ đến $49$ là:

$$\frac{2}{3}; \; \frac{3}{4}; \; \frac{4}{5}; \; \frac{5}{6}; \; \frac{6}{7}; \; \frac{7}{8}; \; \frac{8}{9}; \; \frac{15}{17}; \; \frac{22}{25}; \; \frac{29}{33}; \; \frac{36}{41}; \; \frac{43}{49}.$$

Sai số làm tròn của các phân số trên là $\underline{\Delta}(2/3) = 0{,}21$; $\underline{\Delta}(3/4) = 0{,}13$; $\underline{\Delta}(4/5) = 0{,}076$; $\underline{\Delta}(5/6) = 0{,}042$; $\underline{\Delta}(6/7) = 0{,}019$; $\underline{\Delta}(7/8) = 0{,}00014$; $\underline{\Delta}(8/9) = 0{,}014$; $\underline{\Delta}(15/17) = 0{,}0073$; $\underline{\Delta}(22/25) = 0{,}0049$; $\underline{\Delta}(29/33) = 0{,}0037$; $\underline{\Delta}(36/41) = 0{,}0030$; $\underline{\Delta}(43/49) = 0{,}0025$.

So sánh sai số làm tròn theo mẫu số lớn dần, ta được dãy PSGĐTN đối với $\alpha = 0{,}875133\dots$ là $\dfrac{2}{3}; \dfrac{3}{4}; \dfrac{4}{5}; \dfrac{5}{6}; \dfrac{6}{7}; \dfrac{7}{8}$. PSGĐTN tiếp theo là $\dfrac{820}{937} \approx 0{,}875133404$.

## 3. Ứng dụng phân số gần đúng tốt nhất vào tính lịch

Âm lịch (AL) lấy cơ sở là tháng Mặt trăng (giá trị trung bình của một chu kì giao hội giữa Mặt trăng và Mặt trời, tức là thời gian giữa hai lần trăng tròn). Một tháng Mặt trăng (tháng AL) trung bình bằng $t_A = 29{,}530588\dots$ ngày (khác với một tháng thiên văn trung bình bằng $27{,}321661\dots$ ngày là chu kì quay của Mặt trăng quanh Trái đất).

Như thế *một năm Âm lịch* trung bình bằng $n_A = 12t_A = 354{,}367056\dots$ ngày, còn *một năm Dương lịch* (DL) trung bình bằng $n_D = 365{,}2421896\dots$ ngày, từ đó mỗi năm DL hơn năm AL tương ứng là $n_D - n_A = n_r \approx 10{,}875133\dots$ (ngày).

**Bài toán 1.** *Tìm hai số nguyên dương $a$ và $b$ sao cho trong $b$ năm DL có $a$ ngày nhuận AL với $3 \le b \le 50$, và tính sai số của kết quả, tức là số ngày còn thừa hay còn thiếu.*

*Lời giải.* Biểu diễn $n_r = 10{,}875133\dots$ bằng dãy phân số kề nhau Farey như thí dụ trên. Từ đó có dãy các PSGĐTN $\dfrac{a}{b}$ đối với $n_r$ là:

$$\frac{32}{3}, \; \frac{43}{4}, \; \frac{54}{5}, \; \frac{65}{6}, \; \frac{76}{7}, \; \frac{87}{8}, \; \frac{10190}{937}.$$

Ý nghĩa: Chẳng hạn $\dfrac{87}{8}$ được hiểu là cứ $8$ năm DL thì có $87$ ngày nhuận AL. Sai số mỗi năm là $n_r - \dfrac{87}{8} \approx 10{,}875133 - 10{,}875 \approx -0{,}00013 \approx -\dfrac{1}{7692}$ (ngày AL), tức là sau $7692$ năm thì thừa khoảng $1$ ngày AL.

**Bài toán 2.** *Tìm hai số nguyên dương $b$ (với $3 < b < 240$) và $c$ sao cho $b$ năm DL hơn $b$ năm AL khoảng $c$ tháng nhuận AL, và tính sai số của kết quả.*

*Lời giải.* Ta xét hệ thức $bn_D - bn_A = bn_r \approx ct_A$. Đặt $\theta = \dfrac{n_r}{t_A} \approx \dfrac{10{,}875133}{29{,}530588} \approx 0{,}36826673\dots$ thì trong một năm DL có $n_r = \theta t_A$ ngày nhuận AL. Dãy các PSGĐTN $\dfrac{c}{b}$ đối với $\theta$ với $3 < b < 240$ là:

$$\frac{3}{8}, \; \frac{4}{11}, \; \frac{7}{19}, \; \frac{67}{182}, \; \frac{74}{201}, \; \frac{81}{220}, \; \frac{88}{239}.$$

Chẳng hạn $\dfrac{7}{19}$ (các nhà làm lịch chọn phân số này) được hiểu là: Cứ $19$ năm DL thì có $7$ tháng nhuận AL. Sai số mỗi năm là $n_r - \dfrac{7}{19}t_A \approx (0{,}368266 - 0{,}368421)t_A \approx -0{,}04577 \approx -\dfrac{1}{21}$ ngày AL, tức là sau $21$ năm thừa khoảng $1$ ngày AL.

Để tính các năm DL có nhuận một tháng AL, ta lấy số năm DL chia cho $19$, nếu số dư là $0, 3, 6, 9, 11, 14, 17$ thì các năm DL đó có một tháng nhuận AL. Trong $19 \cdot 3 = 57$ năm từ năm $1975$ đến $2031$, các năm DL sau có một tháng nhuận AL:

| Số dư khi chia cho 19 | $0\ (+3)$ | $3\ (+3)$ | $6\ (+3)$ | $9\ (+2)$ | $11\ (+3)$ | $14\ (+3)$ | $17\ (+2)$ |
|---|---|---|---|---|---|---|---|
| **Năm DL** | 1976 | 1979 | 1982 | 1985 | 1987 | 1990 | 1993 |
| **Tháng nhuận AL** | $8t$ | $6đ$ | $4t$ | $2đ$ | $6t$ | $5t$ | $3t$ |
| **Năm DL** | 1995 | 1998 | 2001 | 2004 | 2006 | 2009 | 2012 |
| **Tháng nhuận AL** | $8t$ | $5t$ | $4t$ | $3t$ | $7t$ | $5t$ | $4t$ |
| **Năm DL** | 2014 | 2017 | 2020 | 2023 | 2025 | 2028 | 2031 |
| **Tháng nhuận AL** | $9t$ | $6t$ | $4t$ | $2t$ | $6t$ | $5t$ | $3đ$ |

*Chú ý:* 1) Tháng nhuận AL được ghi: $8t$ là tháng 8 thiếu, $6đ$ là tháng 6 đủ... 2) Khi chọn đặt tháng AL nào là tháng nhuận người ta còn phải dựa vào số ngày nhuận AL (Bài toán 1), đồng thời phải phù hợp với các tiết khí.
