---
layout: thtt_article
title: "Sử dụng kiến thức biến hình để giải một số bài toán ứng dụng tích phân"
slug: "su-dung-kien-thuc-bien-hinh-de-giai-mot-so-bai-toan-ung-dung-tich-phan"
section: "Diễn đàn dạy học Toán"
author: "Đinh Nguyễn Đông Triều (GV THPT Nguyễn Du, TP. Hồ Chí Minh)"
issue: 587
month: 5
year: 2026
magazine_pages: "19–21, 24"
pages: "19–21, 24"
lang: vi
permalink: /thtt/587/su-dung-kien-thuc-bien-hinh-de-giai-mot-so-bai-toan-ung-dung-tich-phan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Một số bài toán ứng dụng tích phân tính diện tích và thể tích cho học sinh lớp 12 trong sách giáo khoa Toán 12 bộ *Kết nối tri thức với cuộc sống*, cần học sinh nắm vững các kiến thức về phép biến hình. Việc này chúng ta sẽ thấy rõ ràng qua sự phân tích của tác giả như sau. Khi tính toán các diện tích họa tiết, hoa văn hoặc thể tích hình khối, học sinh cần đưa ra được nhận xét về cách tạo hình của chúng, cụ thể như: hình cần tính có trục đối xứng hay không? có tâm đối xứng hay không? hình cần tính có phải là hình tạo ra từ phép tịnh tiến hay không? Hình cần tính tạo ra từ phép quay của bao nhiêu hình?... Như vậy, ta thấy phụ thuộc vào hình đề bài cho học sinh cần phải có nhận xét trước để đưa ra định hướng tính toán.

Trong bài giới thiệu này, tác giả đưa ra một số bài toán để làm sáng tỏ khẳng định trên.

**Thí dụ 1. (Hình có tâm đối xứng)** *Một viên gạch hình vuông có hoa văn hình cánh bướm được mô tả như sau: Hình cánh bướm tạo thành từ đường cong của hàm số bậc ba và đường chéo $$AC$$. Biết $$E, F$$ là hai điểm cực trị của đồ thị hàm số bậc ba. Các kích thước trong hình lấy đơn vị đềximét. Tính diện tích phần không tô màu của viên gạch.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art05-fig01.svg' | relative_url }}" alt="Thí dụ 1 — Viên gạch hoa văn cánh bướm gắn hệ trục tọa độ Oxy">
</figure>

**Phân tích.** Dự đoán hình phẳng tô màu cần tính có tâm đối xứng là $$O$$.

**Lời giải.** Đặt hệ trục $$Oxy$$ vào hình phẳng viên gạch sao cho gốc tọa độ $$O$$ trùng tâm $$O$$ của viên gạch như hình vẽ.

Ta được phương trình đồ thị hàm số bậc ba là $$y = x^3 - 3x$$ ($$-2 \le x \le 2$$) (đồ thị hàm số lẻ có tâm đối xứng là gốc tọa độ).

Phương trình đường chéo $$AC$$ là $$y = x$$ (đồ thị hàm số lẻ có tâm đối xứng là gốc tọa độ).

Vậy hình phẳng tô màu có tâm đối xứng là gốc tọa độ $$O$$. Từ việc phân tích như trên ta tính được diện tích phần không tô màu của viên gạch là:

$$S = 4^2 - 2\int_{0}^{2} \left(x - (x^3 - 3x)\right)\,dx = 8\text{ (dm}^2\text{)}.$$

**Thí dụ 2. (Hình có trục đối xứng)** *Một họa tiết trang trí có hình phẳng tô màu như hình bên dưới. Em hãy tính phần diện tích hình phẳng được tô màu trong hình. Các kích thước trong hình được tính bằng đơn vị đềximét.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art05-fig02.svg' | relative_url }}" alt="Thí dụ 2 — Họa tiết trang trí đối xứng qua đường thẳng y = x">
</figure>

**Phân tích.** Đồ thị hàm số $$y = 2^x$$ đối xứng với đồ thị hàm số $$y = \log_2 x$$ qua đường thẳng $$y = x$$ (chương trình môn Toán lớp 11). Nhận thấy hình tô màu có trục đối xứng là $$y = x$$.

**Lời giải.** Diện tích hình phẳng cần tính bằng hai lần diện tích được giới hạn bởi $$4$$ đường sau: $$y = 2^x$$, $$y = x$$, $$x = 0$$, $$x = 2$$. Vậy ta được:

$$S = 2\int_{0}^{2} (2^x - x)\,dx \approx 4,66\text{ (dm}^2\text{)}.$$

**Thí dụ 3. (Một khối hình được sinh ra bởi hình thang cong tịnh tiến theo một vectơ vuông góc với mặt phẳng chứa hình thang cong)** *Một hồ chứa nước có hình dáng được mô tả như sau: Mặt phẳng $$(ABCD)$$ vuông góc với mặt đáy. Hai đường cong $$AB, CD$$ là hai đường parabol có đỉnh lần lượt tại $$A, D$$; hai cạnh $$AD$$ và $$BC$$ song song với nhau. Các kích thước trong hình được tính bằng đơn vị mét. Hãy tính dung tích của hồ chứa nước.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art05-fig03.svg' | relative_url }}" alt="Thí dụ 3 — Hồ chứa nước có mặt cắt hình thang cong parabol gắn hệ trục Oxy">
</figure>

**Phân tích.** Tạo hình của hồ nước là hình lăng trụ có đáy là hình thang cong $$ABCD$$ tịnh tiến theo vectơ $$\overrightarrow{AA'}$$, vectơ $$\overrightarrow{AA'}$$ vuông góc với mặt phẳng $$(ABCD)$$.

**Lời giải.** Đặt hệ trục $$Oxy$$ vào mặt phẳng $$(ABCD)$$, sao cho gốc tọa độ $$O$$ trùng với điểm $$A$$ (như hình vẽ) ta được phương trình đường cong parabol chứa đường cong $$AB$$ là $$y = -x^2$$.

Vậy ta được dung tích của hồ chứa nước là:

$$V = 6\left(2\int_{-2}^{0} \left(0 - (-x^2)\right)\,dx + 2 \cdot 4\right) = 80\text{ (m}^3\text{)}.$$

**Thí dụ 4. (Một hình khối được sinh ra bởi các hình thang cong, tam giác cong quay quanh một trục)** *Một vật trang trí $$(X)$$ được mô tả như sau: hình dạng khối tròn xoay quay quanh trục $$CC'$$ có chiều cao $$HE = 10\text{ dm}$$, chiều ngang $$H'H = 8\text{ dm}$$. Khi cắt vật $$(X)$$ bởi mặt phẳng chứa trục $$IG$$ thì mặt cắt thu được như phần tô đậm trong hình vẽ. Phần bên trong là đường parabol, bên ngoài là $$2$$ cung tròn. Các kích thước có trong hình được tính bằng đơn vị đềximét. Tính thể tích vật trang trí $$(X)$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art05-fig04.svg' | relative_url }}" alt="Thí dụ 4 — Mặt cắt vật trang trí (X) gắn hệ trục tọa độ Oxy">
</figure>

**Phân tích.** Tạo hình vật trang trí $$(X)$$ là hình khối được sinh ra bởi thang cong $$EE'VT$$ có một cạnh là parabol $$EE'$$, quay quanh trục $$Ox$$ và bỏ đi $$2$$ lần tam giác cong $$BCT$$ quay quanh trục $$Ox$$.

**Lời giải.** Đặt hệ trục $$Oxy$$ sao cho $$C, C'$$ thuộc trục $$Ox$$; $$I, G$$ thuộc trục $$Oy$$ ta được phương trình đường parabol là $$y = \dfrac{1}{4}x^2 + 1$$ ($$-4 \le x \le 4$$), cung tròn $$BC$$ là $$y = \sqrt{25 - (x - 8)^2}$$ ($$3 \le x \le 4$$).

Từ quá trình phân tích phía trên ta tính được thể tích vật trang trí $$(X)$$ như sau:

$$V = \pi\int_{-4}^{4} \left(\frac{1}{4}x^2 + 1\right)^2 dx - 2\pi\int_{3}^{4} \left(25 - (x - 8)^2\right)dx = 45,6\pi\text{ (dm}^3\text{)}.$$
