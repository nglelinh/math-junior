---
layout: thtt_article
title: "Lưu ý khi giải một số bài tập tính đạo hàm – nguyên hàm & Tin buồn"
slug: "14-luu-y-khi-giai-mot-so-bai-tap-tinh-dao-ham-nguyen-ham"
section: "Sai lầm ở đâu?"
author: "Hồ Công Dũng"
issue: 333
month: "03"
year: 2005
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/333/14-luu-y-khi-giai-mot-so-bai-tap-tinh-dao-ham-nguyen-ham/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/333/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

*Hồ Công Dũng*

**Bài toán.** Tính nguyên hàm $I = \int \frac{x-1}{\sqrt[3]{x}}\,dx$.

**Lời giải thường gặp.** Ta có:

$$I = \int \frac{x-1}{\sqrt[3]{x}}\,dx = \int (x-1)x^{-1/3}\,dx = \int \left(x^{2/3} - x^{-1/3}\right)dx = \frac{3}{5}x^{5/3} - \frac{3}{2}x^{2/3} + C.$$

Có lẽ các bạn đã nhận ra bài toán ở trên là một bài tập nguyên hàm của sách giáo khoa Giải tích 12, và lời giải trên rất phổ biến trong học sinh và nhiều tài liệu hiện hành (riêng sách Bài tập Giải tích 12 chỉ đưa ra đáp số không giới thiệu cách giải).

Chúng ta dễ thấy rằng lời giải trên **chỉ đúng khi $x \in (0; +\infty)$**, trong khi đó $f(x) = \frac{x-1}{\sqrt[3]{x}}$ có nguyên hàm trên các khoảng $(-\infty; 0)$ và $(0; +\infty)$. Lỗi sai này diễn ra phổ biến ở nhiều bài tập kiểu này vì khi tính nguyên hàm người giải ít có thói quen lưu ý đến miền liên tục của hàm số và miền xác định của hàm lũy thừa với số mũ hữu tỉ không nguyên hoặc vô tỉ.

### Lời giải đề nghị

- Với $x \in (0; +\infty)$ thì giải như trên, thu được $\frac{3}{5}\sqrt[3]{x^5} - \frac{3}{2}\sqrt[3]{x^2} + C$.
- Với $x \in (-\infty; 0)$, ta có $-x > 0$, do đó:

$$\int \frac{x-1}{\sqrt[3]{x}}\,dx = \int \frac{(-x) + 1}{\sqrt[3]{-x}}\,dx = \int \left[(-x)^{2/3} + (-x)^{-1/3}\right]dx$$

$$= -\frac{3}{5}(-x)^{5/3} - \frac{3}{2}(-x)^{2/3} + C = -\frac{3}{5}\sqrt[3]{(-x)^5} - \frac{3}{2}\sqrt[3]{(-x)^2} + C = \frac{3}{5}\sqrt[3]{x^5} - \frac{3}{2}\sqrt[3]{x^2} + C.$$

Vậy trên mỗi khoảng $(-\infty; 0)$ và $(0; +\infty)$ ta đều có:

$$\int \frac{x-1}{\sqrt[3]{x}}\,dx = \frac{3}{5}\sqrt[3]{x^5} - \frac{3}{2}\sqrt[3]{x^2} + C, \quad \forall x \ne 0.$$

Tương tự như vậy, trong phần bài tập ôn chương I (Đạo hàm) của Giải tích 12, khi giải các bạn cần cẩn thận với các phép biến đổi về lũy thừa của các bài tập dạng dưới đây:

Tìm đạo hàm của các hàm số sau:
- a) $y = \dfrac{a}{\sqrt[3]{x^2}} - \dfrac{b}{x\sqrt[3]{x}}$;
- b) $y = \sqrt[3]{a + bx^3}$;
- c) $y = x^2 \cdot \sqrt[3]{x^2}$.

---

> ### TIN BUỒN
>
> Tòa soạn tạp chí THTT vô cùng thương tiếc báo tin: Nhà giáo **Hồ Công Dũng** sinh ngày 20 tháng 4 năm 1962 tại Thuận An, Thừa Thiên – Huế, đã dạy học tại các trường THPT Hàm Thuận (Thuận Hải), trường THPT chuyên Trần Hưng Đạo (Bình Thuận) và là Chủ tịch Hội đồng Quản trị trường THPT dân lập Lê Lợi thành phố Phan Thiết tỉnh Bình Thuận, do căn bệnh hiểm nghèo đã đột ngột qua đời hồi 6 giờ 30 phút ngày 22 tháng 2 năm 2005.
>
> Nhà giáo Hồ Công Dũng đã có nhiều bài viết trên tạp chí Toán học và Tuổi trẻ, là cộng tác viên thân thiết của tờ báo. Tòa soạn xin chia buồn cùng gia quyến và nhà trường. — *Tạp chí Toán học và Tuổi trẻ*
