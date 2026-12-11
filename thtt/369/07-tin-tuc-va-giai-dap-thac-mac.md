---
layout: thtt_article
title: "Tin tức dạy – học Toán & Giải đáp thắc mắc"
slug: "07-tin-tuc-va-giai-dap-thac-mac"
section: "Tin tức & Giải đáp thắc mắc"
author: "PV, Nguyễn Anh Dũng"
issue: 369
month: "03"
year: 2008
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/369/07-tin-tuc-va-giai-dap-thac-mac/
---

## TIN TỨC DẠY – HỌC TOÁN

Ngày 30-3-2008 sắp tới, tại Trường Đại học Khoa học Tự nhiên – Đại học Quốc gia Hà Nội, Hội Toán học Hà Nội sẽ tổ chức kì thi học sinh giỏi Toán Hà Nội mở rộng năm 2008 (lần 5) dành cho những học sinh giỏi Toán và biết viết lời giải bằng tiếng Anh thuộc hai loại đối tượng:
- Loại Junior (như THCS) gồm các em sinh sau ngày 01-01-1994.
- Loại Senior (như THPT) gồm các em sinh sau ngày 01-01-1992.

Thời gian thi từ 9h30 đến 12h. Thí sinh có mặt lúc 9h tại Trường Đại học Khoa học Tự nhiên, 334 đường Nguyễn Trãi, quận Thanh Xuân, Hà Nội.

Mỗi địa phương (tỉnh, thành phố) được cử 2 đội: đội Junior và đội Senior, mỗi đội 5 em (riêng Hà Nội mỗi đội 15 em) do địa phương tự tuyển chọn và gửi danh sách học sinh dự thi về Ban tổ chức trước ngày 20-3-2008. Những học sinh đoạt giải cao sẽ được chọn dự thi Olympic Singapore mở rộng năm 2008. *(PV)*

## GIẢI ĐÁP THẮC MẮC

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/369/photos/banner-giaidap.webp' | relative_url }}" alt="Chuyên mục Giải đáp thắc mắc">
</figure>

**CÂU HỎI** *(Vũ Lê Minh, lớp 12A1, trường THPT Kim Liên, Q. Đống Đa, Hà Nội).*

*Cho $x, y, z$ là các số thực không âm sao cho $x + y + z = 1$. Tìm giá trị nhỏ nhất (GTNN) của biểu thức $A = x^2 + y^2 + z^2 + 4xyz$.*

**TRẢ LỜI.** Vì $x, y, z$ là các số không âm thỏa mãn $x + y + z = 1$ nên ít nhất một trong ba số $x, y, z$ thuộc đoạn $\left[0; \dfrac{1}{3}\right]$. Giả sử $z \in \left[0; \dfrac{1}{3}\right]$.

Với mỗi giá trị $z$, thay $y = 1 - z - x$ và biến đổi, ta được

$$A = 2(1 - 2z)x^2 - 2(2z^2 - 3z + 1)x + 2z^2 - 2z + 1 = f(x).$$

Vì $f(x)$ là hàm số bậc hai với hệ số $a = 2(1 - 2z) > 0$ nên nó đạt GTNN khi

$$x = -\frac{b}{2a} = \frac{1 - z}{2} \Rightarrow y = \frac{1 - z}{2}.$$

Khi đó

$$A \ge f\left(\frac{1 - z}{2}\right) = z^3 - \frac{z^2}{2} + \frac{1}{2} = g(z).$$

Lại có $g'(z) = z(3z - 1) \le 0$ với mọi $z \in \left[0; \dfrac{1}{3}\right]$; hàm số $g(z)$ nghịch biến trong $\left[0; \dfrac{1}{3}\right]$ nên

$$A \ge g(z) \ge g\left(\frac{1}{3}\right) = \frac{13}{27}.$$

Ta được $\min A = \dfrac{13}{27}$ khi $x = y = z = \dfrac{1}{3}$. $\square$

**Lưu ý.**
1. Nếu ba số thực không âm có tổng bằng $a$ thì ít nhất một trong các số đó thuộc đoạn $\left[0; \dfrac{a}{3}\right]$ và một số thuộc đoạn $\left[\dfrac{2a}{3}; a\right]$ *(chính xác hơn là có ít nhất một số thuộc $\left[\dfrac{a}{3}; a\right]$)*.
2. Khi tìm GTNN (hoặc GTLN) của biểu thức $P = P(x, y, z)$ với $x, y, z$ thỏa mãn một điều kiện nào đó, trong nhiều trường hợp, ta có thể làm như sau:
   - Tính $y$ theo $x, z$.
   - Viết $P = f(x)$, coi $z$ là một tham số.
   - Tìm GTNN (hoặc GTLN) của $f(x)$, ta được $P = f(x) \ge g(z)$ (hoặc $P = f(x) \le g(z)$).
   - Tìm GTNN (hoặc GTLN) của $g(z)$; suy ra GTNN (hoặc GTLN) của $P$.

*(Nguyễn Anh Dũng)*
