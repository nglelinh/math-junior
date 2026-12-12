---
layout: thtt_article
title: "Sai lầm ở đâu?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI – Trần Minh Hiền"
issue: 563
month: 5
year: 2024
magazine_pages: "47, 42"
pages: "47, 42"
lang: vi
permalink: /thtt/563/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/563/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### GIẢI ĐÁP: KẾT QUẢ ĐÃ ĐÚNG CHƯA?
*(Đề đăng trên TH&TT số 558, tháng 12 năm 2023)*

**Phân tích sai lầm.** Cả hai bạn Khánh Linh và Đăng Vinh đều sai lầm khi nhận định rằng $\dfrac{z}{z - 4}$ là số thuần ảo khi và chỉ khi $x^2 - 4x + y^2 = 0$. Nếu $\dfrac{z}{z - 4}$ là số thuần ảo thì $x^2 - 4x + y^2 = 0$, nhưng điều ngược lại không đúng (còn cần điều kiện mẫu khác $0$, tức $(x - 4)^2 + y^2 \neq 0$).

**Lời giải đúng.** Gọi $z = x + iy$ với $x, y \in \mathbb{R}$ và $i$ là đơn vị ảo. Khi đó $\lvert z - 3i \rvert = 5$ trở thành $x^2 + (y - 3)^2 = 25$ (1). Ta có:
$$\frac{z}{z - 4} = \frac{x + iy}{x + iy - 4} = \frac{(x + iy)(x - 4 - iy)}{(x - 4)^2 + y^2} = \frac{(x^2 - 4x + y^2) - 4yi}{(x - 4)^2 + y^2}.$$
Số $\dfrac{z}{z - 4}$ là số thuần ảo khi và chỉ khi $\begin{cases} x^2 - 4x + y^2 = 0 & (2) \\ (x - 4)^2 + y^2 \neq 0 & (3). \end{cases}$

Từ (1) và (2) ta có hệ phương trình:
$$\begin{cases} x^2 + (y - 3)^2 = 25 \\ x^2 - 4x + y^2 = 0 \end{cases} \Leftrightarrow \begin{cases} 2x - 3y = 8 \\ x^2 - 4x + y^2 = 0 \end{cases} \Leftrightarrow \begin{cases} y = \dfrac{2x - 8}{3} \\ 13x^2 - 68x + 64 = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} \begin{cases} x = 4 \\ y = 0 \end{cases} \\ \begin{cases} x = \dfrac{16}{13} \\ y = -\dfrac{24}{13}. \end{cases} \end{array}\right.$$
Đối chiếu với điều kiện (3), nghiệm $(4; 0)$ bị loại, chỉ còn nghiệm $\left(\dfrac{16}{13}; -\dfrac{24}{13}\right)$. Chứng tỏ có duy nhất số phức $z = \dfrac{16}{13} - \dfrac{24}{13}i$ thỏa mãn bài toán. Chọn đáp án **C**.

*Nhận xét:* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng. — **KIHIVI**

### BÀI TOÁN SỐ PHỨC (Kỳ mới)

Trong tiết ôn luyện để chuẩn bị kỳ thi THPT quốc gia năm 2024 của lớp 12A, thầy giáo đưa ra một đề toán, phát triển của đề minh họa môn Toán năm 2023 của Bộ Giáo dục và Đào tạo, cụ thể như sau:

**Đề bài.** *Tìm tập hợp số phức $z$ thỏa mãn điều kiện $\lvert z^2 - 3 - 4i \rvert = 2\lvert z \rvert$.*

Vì bài tập này đã quen thuộc, rất nhiều học sinh giơ tay xung phong lên giải, thầy giáo chọn bạn *Trang*, lớp trưởng của lớp và cũng giỏi nhất lớp lên bảng trình bày lời giải. Dưới đây là lời giải của bạn Trang:

**Lời giải của bạn Trang:** Sử dụng tính chất $\lvert A - B \rvert \ge \big\lvert \lvert A \rvert - \lvert B \rvert \big\rvert$, ta có:
$$2\lvert z \rvert = \lvert z^2 - (3 + 4i) \rvert \ge \big\lvert \lvert z \rvert^2 - \lvert 3 + 4i \rvert \big\rvert = \big\lvert \lvert z \rvert^2 - 5 \big\rvert.$$
Bình phương hai vế, ta có:
$$4\lvert z \rvert^2 \ge \lvert z \rvert^4 - 10\lvert z \rvert^2 + 25 \Leftrightarrow 7 - 2\sqrt{6} \le \lvert z \rvert^2 \le 7 + 2\sqrt{6} \Rightarrow \sqrt{6} - 1 \le \lvert z \rvert \le \sqrt{6} + 1.$$
Như vậy, tập hợp các số phức $z$ là hình vành khuyên, nằm trong đường tròn tâm $(0, 0)$ bán kính $\sqrt{6} + 1$ và nằm ngoài đường tròn tâm $(0, 0)$ bán kính $\sqrt{6} - 1$, kể cả biên của hai đường tròn.

Sau khi bạn hoàn thành lời giải, rất nhiều bạn tán thành và vỗ tay khen ngợi về một lời giải ngắn gọn và hay. Bất chợt, thầy giáo đặt câu hỏi: *"Lời giải của bạn đã chính xác hay chưa?"*, làm cả lớp suy nghĩ và không biết giải quyết thế nào? Bạn nào có thể giúp lớp 12A với một lời giải chính xác!

*Trần Minh Hiền (GV THPT chuyên Quang Trung, Bình Phước)*
