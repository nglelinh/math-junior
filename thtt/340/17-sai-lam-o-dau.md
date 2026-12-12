---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Bài giải quá gọn!» & Chấm bài kiểm tra"
slug: 17-sai-lam-o-dau
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Cao Xuân Nam"
issue: 340
month: "10"
year: 2005
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/340/17-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Tiêu đề mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Bài giải quá gọn!

*(Đề đăng trên THTT số 337, tháng 7 năm 2005)*

### Chỉ ra sai lầm

Theo cách đánh giá các bất đẳng thức:

$$IH \le IM = \frac{AC}{2} \le R \quad \text{và} \quad S_{IAC} = \frac{1}{2} IH \cdot AC \le \frac{1}{2} R \cdot 2R = R^2.$$

Ta thấy $S_{IAC} = R^2$ khi và chỉ khi $IH = IM = R$ và $AC = 2R$. Khi đó $AC$ là đường kính của đường tròn $(O)$ và điểm $I$ nằm trên đường tròn $(O)$. Điều này trái với giả thiết $I$ nằm *trong* đường tròn $(O)$. Vậy không thể xảy ra giá trị lớn nhất của $S_{IAC}$ bằng $R^2$.

### Lời giải đúng

*(Theo bạn Dương Minh Tiến, lớp 11TL, THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/slod-hinh-duong-tron.svg' | relative_url }}" alt="Hình vẽ lời giải đúng bài Bài giải quá gọn!">
  <figcaption>Dựng đường kính $DE$ của đường tròn $(O)$ và xét phương tích của điểm $I$</figcaption>
</figure>

Dựng đường kính $DE$ của đường tròn $(O)$, khi đó tứ giác $ABCE$ là hình thang cân, dẫn đến $BC = AE$. Ta có:

$$IA^2 + ID^2 = AD^2, \qquad IB^2 + IC^2 = BC^2$$

suy ra:

$$IA^2 + IB^2 + IC^2 + ID^2 = AD^2 + BC^2 = AD^2 + AE^2 = 4R^2. \tag{1}$$

Giả sử đường thẳng $IO$ cắt đường tròn $(O)$ tại $P, N$. Khi đó theo phương tích của điểm $I$ đối với $(O)$:

$$IA \cdot IB = IC \cdot ID = IP \cdot IN = (R + OI)(R - OI) = R^2 - OI^2 > 0,$$

suy ra:

$$IB = \frac{R^2 - OI^2}{IA}, \qquad ID = \frac{R^2 - OI^2}{IC}.$$

Thay vào $(1)$ ta được:

$$(IA^2 + IC^2)\left[1 + \frac{(R^2 - OI^2)^2}{IA^2 \cdot IC^2}\right] = 4R^2.$$

Do $IA^2 + IC^2 \ge 2 IA \cdot IC$ nên ta có:

$$2 IA \cdot IC \left[1 + \frac{(R^2 - OI^2)^2}{IA^2 \cdot IC^2}\right] \le 4R^2. \tag{2}$$

Đặt $S$ là diện tích tam giác $IAC$ thì $2S = IA \cdot IC$. Từ $(2)$ ta thu được:

$$4S^2 - 4R^2 S + (R^2 - OI^2)^2 \le 0 \implies \frac{R^2 - OI\sqrt{2R^2 - OI^2}}{2} \le S \le \frac{R^2 + OI\sqrt{2R^2 - OI^2}}{2}.$$

Vậy giá trị lớn nhất của diện tích tam giác $IAC$ là:

$$\max S_{IAC} = \frac{R^2 + OI\sqrt{2R^2 - OI^2}}{2},$$

đạt được khi và chỉ khi $IA = IC = \sqrt{R^2 + OI\sqrt{2R^2 - OI^2}}$.

Ngoài bạn Dương Minh Tiến, các bạn sau cũng có đáp án đúng: Vũ Hồng Toản (K18A, THPT chuyên Lí, ĐHKHTN – ĐHQG Hà Nội), Lê Tiến Thành (10A1, THPT Quế Võ I, Bắc Ninh), Ngô Văn Tuấn Anh (TX Bắc Ninh), Đặng Văn Thanh (12A, THPT Khúc Thừa Dụ, Ninh Giang, Hải Dương), Nguyễn Phương Hoàng (11B1, THPT Lê Văn Hưu, Thiệu Hóa, Thanh Hóa).

*Ngọc Hiển*

## Đề kì này: Chấm bài kiểm tra

Trong giờ kiểm tra 15 phút, một giáo viên cho bài toán về phương trình vô tỉ với nội dung:

**Đề bài:** Xác định các giá trị của tham số $m$ để phương trình sau có nghiệm:

$$\sqrt{7 - x} + \sqrt{2 + x} - \sqrt{(7 - x)(2 + x)} = m.$$

**Một học sinh giải như sau:**

Điều kiện: $-2 \le x \le 7$.

Đặt $\sqrt{7 - x} + \sqrt{2 + x} = t$ $(1)$ với $t \ge 0$.

Theo bất đẳng thức Bu-nhi-a-cốp-xki: $\sqrt{7 - x} + \sqrt{2 + x} \le 3\sqrt{2}$ nên $0 \le t \le 3\sqrt{2}$. Bình phương hai vế của $(1)$ được $\sqrt{(7 - x)(2 + x)} = \frac{t^2 - 9}{2}$.

Phương trình đã cho trở thành:

$$-\frac{t^2}{2} + t + \frac{9}{2} = m. \tag{2}$$

Phương trình ban đầu có nghiệm khi phương trình $(2)$ có nghiệm với $0 \le t \le 3\sqrt{2}$. Đặt $y = -\frac{t^2}{2} + t + \frac{9}{2}$, ta tính được $y' = -t + 1$, $y' = 0 \Leftrightarrow t = 1$.

Lập bảng biến thiên của hàm $y$ trên $[0;\, 3\sqrt{2}]$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/340/figures/slod-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên của hàm số y trên [0; 3 căn 2]">
  <figcaption>Bảng biến thiên của hàm $y = -\frac{t^2}{2} + t + \frac{9}{2}$ trên $[0;\, 3\sqrt{2}]$ trong bài làm của học sinh</figcaption>
</figure>

Từ bảng biến thiên và $\frac{6\sqrt{2} - 9}{2} < \frac{9}{2}$, suy ra phương trình đã cho có nghiệm khi $\frac{6\sqrt{2} - 9}{2} \le m \le 5$.

Các bạn hãy cùng tôi chấm bài kiểm tra này nhé.

*Cao Xuân Nam (GV THPT chuyên Hà Giang)*
