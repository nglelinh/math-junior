---
layout: thtt_article
title: "Bàn về hai tập nghiệm"
slug: "05-ban-ve-hai-tap-nghiem"
section: "Trao đổi giảng dạy"
author: "Lê Thống Nhất"
issue: 238
month: "04"
year: 1997
magazine_pages: "13"
pages: "13"
lang: vi
permalink: /thtt/238/05-ban-ve-hai-tap-nghiem/
---

Các vấn đề nêu ra của Tòa soạn cuối bài viết *«Đôi khi tưởng là đúng»* (số 236, tháng 2/1997) đã nhận được sự hưởng ứng trao đổi sôi nổi của nhiều bạn học sinh và các thầy giáo. Trong đó, ý kiến của bạn **Hà Tiến Dũng** ($12C_1$, THPT Hoàng Quốc Việt, Mạo Khê, Đông Triều, Quảng Ninh) là xác đáng nhất:

Xét phương trình:
$$A + B + 3\sqrt[3]{AB}\cdot C = C^3 \quad (*)$$
Biến đổi hằng đẳng thức:
$$(*) \iff \frac{1}{2}\left(\sqrt[3]{A} + \sqrt[3]{B} - C\right)\left[\left(\sqrt[3]{A} + C\right)^2 + \left(\sqrt[3]{B} + C\right)^2 + \left(\sqrt[3]{A} - \sqrt[3]{B}\right)^2\right] = 0$$
$$\iff \left[\begin{array}{l} \sqrt[3]{A} + \sqrt[3]{B} = C & (**) \\ \sqrt[3]{A} = \sqrt[3]{B} = -C & (***) \end{array}\right.$$

Từ đó ta có hai trường hợp:
1. Nếu $(***)$ vô nghiệm thì $(*) \iff (**)$.
2. Nếu $(***)$ có nghiệm $x = \alpha$ thì xảy ra hai khả năng:
   - *Khả năng 1:* $x = \alpha$ thỏa mãn $(**) \iff x = \alpha$ là nghiệm của hệ $A = B = C = 0$.
   - *Khả năng 2:* $x = \alpha$ không thỏa mãn $(**)$, thì $(*)$ và $(**)$ không tương đương vì $x = \alpha$ là nghiệm của $(*)$ nhưng không là nghiệm của $(**)$.

### Lược đồ xét phương trình $(**)$

Từ phân tích trên, để giải phương trình $\sqrt[3]{A} + \sqrt[3]{B} = C$ $(**)$ thông qua phương trình lập phương $(*)$, ta thực hiện theo $3$ bước:

1. **Bước 1:** Viết $(*)$ về dạng tương đương với tuyển gồm $(**)$ và $(***)$.
2. **Bước 2:** Giải hệ $(***)$:
   - Nếu $(***)$ vô nghiệm thì $(**) \iff (*)$.
   - Nếu $(***)$ có nghiệm $x = \alpha$ thỏa mãn $A = B = C = 0$ thì $x = \alpha$ là nghiệm của $(**)$.
   - Nếu $(***)$ có nghiệm $x = \alpha$ không thỏa mãn $A = B = C = 0$ thì $x = \alpha$ không là nghiệm của $(**)$.
3. **Bước 3:** Kết luận tập nghiệm của $(**)$ gồm:
   - Các nghiệm của $(*)$ không thỏa mãn $(***)$, hợp với
   - Các nghiệm của $(***)$ thỏa mãn $A = B = C = 0$.

### Lưu ý và ví dụ minh họa

- Một số bạn cho rằng hễ nghiệm của $(*)$ thỏa mãn $(***)$ thì không phải nghiệm của $(**)$. Đây là ý kiến sai lầm (vì bỏ sót trường hợp $A = B = C = 0$).
- Trở lại $2$ thí dụ trong bài viết của tác giả Nguyễn Doanh Hòa:
  - *Thí dụ 1:* $(***)$ vô nghiệm nên $(*) \iff (**)$.
  - *Thí dụ 2:* $(***)$ có nghiệm $x = 0$ không thỏa mãn $A = B = C = 0$ nên $x = 0$ không là nghiệm của $(**)$.
- Có bạn chọn cách thử trực tiếp tất cả các nghiệm của $(*)$ vào $(**)$, kể cả nghiệm phức tạp $x = \pm \dfrac{1}{2\sqrt{2}}\sqrt{2 \pm 3\sqrt{3}}$ của thí dụ 1; cách làm này quá phức tạp vì chưa tìm ra giải pháp tối ưu.

Các bạn Phạm Văn Thành (11T, PTTH Lam Sơn, Thanh Hóa) và Lê Cường (12D, PTTH Hùng Vương, Phú Thọ) cũng gửi ý kiến trao đổi tốt.
