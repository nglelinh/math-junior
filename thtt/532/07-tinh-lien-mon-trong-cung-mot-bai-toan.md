---
layout: thtt_article
title: "Tính liên môn trong cùng một bài toán"
issue: 532
order: 7
section: "Diễn đàn dạy học toán"
authors: "Hoàng Ngự Huấn – Phạm Tuấn Cường – Lê Thị Hương Giang (Đại học Mỏ – Địa chất)"
pages: "32–34"
permalink: /thtt/532/tinh-lien-mon-trong-cung-mot-bai-toan/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán" loading="lazy">
</figure>

Trong nhiều sách giáo khoa toán về đại số và giải tích có chủ đề: *"Các ví dụ áp dụng tích phân trong vật lý và hình học"*. Phân bố chương trình dành cho nó là hai tiết. Điều đó có nghĩa là học sinh phải "chạy" qua các bài tập. Ngoài ra, danh sách các bài toán dạng này là rất lớn, gồm các dạng bài như: Xác định công xây dựng kim tự tháp, tính lượng chất lỏng chảy ra hay bơm vào bình, xác định năng lượng hay lực tác động giữa các vật thể có hình khối khác nhau, tính mômen quán tính của vật, chuyển động của vật trước sức cản của môi trường (sức cản tỷ lệ thuận với vận tốc của vật hay tỷ lệ thuận với bình phương vận tốc), bài toán về sự nhân lên của vi trùng, phân rã phóng xạ, về sự nguội lạnh của vật thể hay sự hụt điện tích của các dây dẫn, ... Rất nhiều giáo viên "không lưu ý" tới chủ đề này. Đưa những chủ đề này vào chuẩn bị cho kỳ thi "Tốt nghiệp THPT Quốc gia" là không mấy khả quan. Ngoài ra ở nhiều trường phổ thông ở nước ngoài, tích phân và ứng dụng của nó được nghiên cứu rất tỉ mỉ. Chương trình của họ có định hướng thực nghiệm tốt hơn của ta.

Theo ý kiến của chúng tôi, đối với các học sinh có sự ham thích với các môn toán lý cần có thêm một khóa học bổ sung theo chuyên đề ứng dụng của tích phân xác định với thời lượng là 5 hay 6 tiết. Dưới đây chúng tôi sẽ đưa ra bài toán về ứng dụng của tích phân có liên quan tới một số lĩnh vực của toán học. Đó là bài toán về áp suất của chất lỏng lên tấm phẳng dựng đứng có hình dạng xác định (ví dụ như cái bè trên sông, vỏ của tàu thuyền).

*Trên hình 1 là tấm phẳng đứng chịu áp lực của chất lỏng. Mực của chất lỏng trùng với trục $Oy$. Lực tác động lên khoảng có độ dài $l$ và chiều cao nhỏ $\mathrm{d}x$ bằng $\mathrm{d}F = \rho g x \cdot l \cdot \mathrm{d}x$, trong đó $\rho g x$ là áp suất của chất lỏng có mật độ $\rho$ lên chiều sâu $x$, $g \approx 9{,}80665\ \mathrm{m/s^2}$ là gia tốc rơi tự do. Như vậy áp lực của chất lỏng lên toàn bộ tấm phẳng bằng tích phân*
$$F = \int_0^h \rho \cdot g \cdot x \cdot l(x)\,\mathrm{d}x \quad (1).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-07-h1.svg' | relative_url }}" alt="Hình 1: Tấm phẳng đứng chịu áp lực chất lỏng" loading="lazy">
  <figcaption>Hình 1</figcaption>
</figure>

Công thức có dạng tổng quát và bạn đọc chỉ cần chọn hình dạng cụ thể của tấm phẳng và các dữ liệu số để tính toán.

Ta cũng có thể xem xét công thức này dưới một góc cạnh khác. Nếu coi tích $l\cdot \mathrm{d}x$ là phần tử diện tích và đưa vào tọa độ của khối tâm của bản phẳng bằng tích phân $x_c = \frac{1}{S_0}\int_0^h x\,\mathrm{d}S$, trong đó $S_0$ là diện tích của tấm phẳng. Khi đó, ta thu được công thức tính áp lực lên tấm phẳng:
$$F = \rho \cdot g \cdot x_c \cdot S_0 \quad (2).$$

**Bài toán 1.** *Giả sử tấm phẳng đứng có hình dạng là tam giác với đáy là $a$ trùng với mực nước, chiều cao của tam giác là $h$ (h.2).*

Từ sự đồng dạng của các tam giác, suy ra tỷ lệ $\frac{a}{l} = \frac{h}{h - x}$. Từ đây ta có $l(x) = a\!\left(1 - \frac{x}{h}\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-07-h2.svg' | relative_url }}" alt="Hình 2: Tấm phẳng hình tam giác" loading="lazy">
  <figcaption>Hình 2</figcaption>
</figure>

Tính áp lực theo công thức (1):
$$F = \rho \cdot g \cdot \int_0^h a\!\left(x - \frac{x^2}{h}\right)\mathrm{d}x = \rho \cdot g \cdot a \cdot \frac{h^2}{6}.$$
Như đã biết, khối tâm của tam giác nằm tại giao điểm của các trung tuyến. Vì vậy ta có thể thu được công thức một cách đơn giản hơn bằng cách thay $x_c = \frac{h}{3}$ – tọa độ của khối tâm của tam giác và diện tích $S_0 = \frac{1}{2}ah$.

**Bài toán 2.** *Giả sử biên của tấm bản là parabol dạng $y^2 = a^2\!\left(1 - \frac{x}{h}\right)$ (h.3).*

Vì $l = 2y = 2a\sqrt{1 - \frac{x}{h}}$ nên ta phải tính tích phân
$$F = 2\rho g a \int_0^h x\sqrt{1 - \frac{x}{h}}\,\mathrm{d}x \quad \text{hay} \quad F = 2\rho g a h^2 \int_0^1 t\sqrt{1 - t}\,\mathrm{d}t.$$
Biến đổi ta thu được
$$\int_0^1 t\sqrt{1 - t}\,\mathrm{d}t = \int_0^1 \sqrt{(1 - t)^3}\,\mathrm{d}(1 - t) - \int_0^1 \sqrt{1 - t}\,\mathrm{d}(1 - t) = \frac{4}{15}.$$
Như vậy $F = \frac{8}{15}\rho \cdot g \cdot a \cdot h^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-07-h3.svg' | relative_url }}" alt="Hình 3: Tấm phẳng hình parabol" loading="lazy">
  <figcaption>Hình 3</figcaption>
</figure>

Mặc dù tích phân này cũng xuất hiện trong chương trình phổ thông nhưng nó vẫn được coi là rất khó. Có một cách để tránh bài toán khó này. Đó là: ta chỉ cần chú ý tới công thức (2). Vấn đề là tích $x_c \cdot S_0$ xuất hiện ở định lý (Pappus – Guldin): *Thể tích vật tròn xoay tạo bởi hình phẳng quay xung quanh trục không cắt hình phẳng và cùng nằm trong mặt phẳng này bằng diện tích hình phẳng nhân với độ dài đường tròn đi qua khối tâm của nó:*
$$V = 2\pi \cdot x_c \cdot S_0.$$
Như vậy công thức tính áp lực là rất đơn giản:
$$F = \rho \cdot g \cdot \frac{V}{2\pi} \quad (3),$$
trong đó $V$ là thể tích của vật thể tròn xoay tạo bởi tấm bản quay quanh trục $Oy$. Vì ta đang làm việc với vật thể tròn xoay xung quanh trục $Oy$ nên ta cần phải tìm tích phân đơn giản hơn để tính so với phương pháp đầu tiên:
$$V = 2\pi \int_0^a x^2\,\mathrm{d}y = 2\pi \cdot h^2 \int_0^a \left(1 - \frac{y^2}{a^2}\right)^2 \mathrm{d}y = \frac{16}{15}\pi \cdot a \cdot h^2.$$

**Bài toán 3.** *Giả sử tấm bản đứng có hình dạng là nửa elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ (h.4).*

Khi đó ta có thể tiến hành tính toán đơn giản hơn một cách rõ rệt. Để tính thể tích của vật thể tròn xoay, ta sẽ sử dụng định lý Newton – Simpson: *Nếu diện tích của thiết diện được tạo ra khi cắt vật thể bằng mặt phẳng $z = \mathrm{const}$ có dạng $S(z) = az^3 + bz^2 + cz + d,\ 0 \le z \le h$ thì phần thể tích của vật thể nằm giữa các mặt phẳng $z = 0$ và $z = h$ bằng*
$$V = \frac{h}{6}\left(S(0) + S(h) + 4S\!\left(\frac{h}{2}\right)\right).$$
Trong trường hợp của chúng ta $S(-b) = S(b) = 0$ (tiết diện suy biến tại một điểm) và $S(0) = \pi a^2$ (tiết diện là đường tròn bán kính là $a$), ta thu được:
$$V = \frac{2b}{6}\bigl(S(-b) + 4\pi a^2 + S(b)\bigr) = \frac{4}{3}\pi a^2 b.$$
Vì vậy áp lực bằng:
$$F = \frac{2}{3}\rho \cdot g \cdot a^2 \cdot b.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-07-h4.svg' | relative_url }}" alt="Hình 4: Tấm phẳng hình nửa elip" loading="lazy">
  <figcaption>Hình 4</figcaption>
</figure>

Công thức (3) là công thức tổng quát. Bạn đọc với khả năng sáng tạo cao có thể kết lập một chuỗi các hình hình học để thu được một lớp rộng các bài toán. Và quả thật, trong trường hợp tấm bản là hình thang, hình chữ nhật, nửa hình tròn – thể tích của vật tròn xoay của chúng là dễ dàng thu được. Trên thực tế, đây không phải là bài toán vật lý mà hoàn toàn là hình học.
