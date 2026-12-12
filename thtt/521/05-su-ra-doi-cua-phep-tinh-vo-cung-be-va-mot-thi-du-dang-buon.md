---
layout: thtt_article
title: "Sự ra đời của phép tính vô cùng bé và một thí dụ đáng buồn..."
slug: "05-su-ra-doi-cua-phep-tinh-vo-cung-be-va-mot-thi-du-dang-buon"
section: "Lịch sử Toán học"
author: "Nguyễn Thủy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 521
month: 11
year: 2020
magazine_pages: "16–19"
pages: "16–19"
lang: vi
permalink: /thtt/521/05-su-ra-doi-cua-phep-tinh-vo-cung-be-va-mot-thi-du-dang-buon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/521/photos/sec-lsth.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

Bài viết của tác giả Nguyễn Thủy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội) phác họa tiến trình lịch sử hình thành phép tính vi phân – tích phân (phép tính các vô cùng bé, PTVCB) theo bốn chặng chính, đồng thời nhắc lại cuộc tranh chấp quyền ưu tiên nổi tiếng giữa hai nhà toán học Isaac Newton và Gottfried Wilhelm Leibniz.

### I. Quá trình hình thành phép tính tích phân

Khác với trật tự giảng dạy hiện đại (vi phân trước, tích phân sau), trong lịch sử nhân loại phép tính tích phân (PTTP) nảy sinh sớm hơn từ nhu cầu tính diện tích, thể tích và trọng tâm:
- **Thời cổ đại:** Archimedes đặt nền móng qua các công trình về hình cầu, hình trụ và đường xoắn ốc.
- **Thế kỷ XVII:** Nhiều nhà toán học như J. Kepler (1571–1630), B. Cavalieri (1598–1647), E. Torricelli (1608–1647), P. Fermat (1601–1665), B. Pascal (1623–1662) và I. Barrow (1630–1677) phát triển phương pháp bất khả phân và các phép tính thể tích tròn xoay (như tác phẩm năm 1615 của Kepler tính thể tích 87 vật thể tròn xoay). Tuy nhiên, mỗi dạng bài vẫn cần một cách lập tổng và lấy giới hạn riêng biệt.
- **Hai hướng tiếp cận độc lập:**
  - **I. Newton (1643–1727)** coi tích phân (*fluent*) trước hết là nguyên hàm (tích phân bất định).
  - **G. Leibniz (1646–1716)** xem tích phân là tổng vô hạn các hình chữ nhật vô cùng bé $y\,dx$, đưa ra ký hiệu $\int y\,dx$ (năm 1686 nhấn mạnh vai trò không thể thiếu của vi phân $dx$, và năm 1693 chỉ ra mối liên hệ với hàm $F(x)$ có độ dốc $F'(x) = f(x)$).

### II. Quá trình hình thành phép tính vi phân

Phép tính vi phân (PTVP) gắn với bài toán tìm tiếp tuyến của đường cong và khảo sát tính chất địa phương của hàm số:
- Từ ý tưởng tam giác vô cùng bé (tam giác đặc trưng thỏa $ds^2 = dx^2 + dy^2$) của Archimedes, các nhà toán học thế kỷ XVII như P. Fermat (1629, tìm cực trị và tiếp tuyến bằng giới hạn cát tuyến), R. Descartes, G. Roberval, E. Torricelli (góc nhìn động học coi tiếp tuyến là phương vận tốc), Ch. Huygens, B. Pascal và I. Barrow đã từng bước xây dựng công cụ vi phân.
- Năm 1669, I. Barrow truyền lại ghế giáo sư tại Đại học Cambridge cùng các bài giảng quang học – hình học cho học trò I. Newton.
- **Hệ thống của Newton:** Xây dựng phương pháp *fluxio* (thông lượng, xuất bản năm 1736 sau khi ông mất), dùng ký hiệu $\dot{y}, \dot{z}$ cho đạo hàm theo thời gian và $\dot{y}o, \dot{z}o$ cho số gia vô cùng bé.
- **Hệ thống của Leibniz:** Lấy vi phân ($d$, viết tắt từ *differentia*) làm khái niệm trung tâm, ký hiệu đạo hàm $\dfrac{dy}{dx}$ và công bố bài báo nền tảng đầu tiên dài 6 trang trên tạp chí *Acta Eruditorum* năm 1684. Hệ ký hiệu này được sử dụng rộng rãi cho tới ngày nay.

### III. Định lý cơ bản của giải tích và sự thống nhất hai phép tính

Bước ngoặt kết nối PTTP và PTVP thuộc về **I. Barrow** (1669), người đầu tiên phát hiện tính ngược nhau giữa bài toán cầu phương và bài toán tiếp tuyến. Dưới dạng giải tích hiện đại:
1. Nếu $F(x) = \displaystyle\int_0^x f(t)\,dt$ thì $F'(x) = f(x)$.
2. Nếu $z = \dfrac{df}{dx}$ thì $\displaystyle\int_0^x z\,dt = f(x)$ (với $f(0) = 0$).

Từ kết quả nền tảng này (Định lý Torricelli–Barrow hay Định lý cơ bản của giải tích), Newton và Leibniz thiết lập công thức tổng quát:
$$\int_a^b f(x)\,dx = \left. F(x) \right|_a^b = F(b) - F(a).$$
Chẳng hạn, trên *Acta Eruditorum* (1684–1686), từ $d\!\left(\dfrac{y^2}{2}\right) = y\,dy$, Leibniz viết $\int y\,dy = \dfrac{y^2}{2}$, chỉ rõ hai phép toán $\int$ và $d$ đối ngược nhau. Đến năm 1696, G. de L'Hospital xuất bản cuốn giáo trình đầu tiên về giải tích vô cùng bé (có trình bày quy tắc L'Hospital ở mục §163, vốn do J. Bernoulli phát hiện và truyền đạt). Như nhiều nhà sử học toán học (R. Courant, H. Robbins) nhận định, PTVCB là kết tinh của hàng thế kỷ phát triển mà Newton và Leibniz là hai người hoàn thiện độc lập.

### IV. Cuộc tranh chấp quyền ưu tiên phát minh

Bài viết điểm lại nhận định của các nhà sử học và khoa học (D. J. Struik, S. Hawking, G. F. Simmons) về cuộc tranh cãi căng thẳng giữa giới học thuật Anh và châu Âu lục địa:
- Giới sử học hiện đại đều thống nhất Newton tìm ra phương pháp thông lượng sớm hơn (khoảng 1665–1666) nhưng công bố muộn (1704–1736), còn Leibniz phát minh độc lập (1673–1676) và công bố sớm hơn (1684–1686) với hệ ký hiệu vượt trội, tạo động lực phát triển mạnh mẽ cho giải tích châu Âu.
- Khi tranh cãi nổ ra, Hội Hoàng gia Anh (khi đó do Newton làm Chủ tịch) đã lập ủy ban nghiêng hẳn về phía Newton và quy kết Leibniz đạo văn, gây tổn thương sâu sắc cho tình đoàn kết khoa học.
- Sự tương phản cuối đời của hai bậc thiên tài: Newton (mất 1727) được phong tước Hiệp sĩ và an táng trang trọng tại Tu viện Westminster; trong khi Leibniz (mất 1716) ra đi lặng lẽ, chỉ có Viện Hàn lâm Khoa học Paris tổ chức lễ tưởng niệm, và về sau D. Diderot ca ngợi tầm vóc của ông với nước Đức ngang hàng cả Plato, Aristotle và Archimedes đối với Hy Lạp cổ đại.

Thành tựu của phép tính vô cùng bé đã biến toán học thành khoa học về các đại lượng biến thiên, mở đường cho A. Cauchy, K. Weierstrass, R. Dedekind và G. Cantor xây dựng nền tảng chặt chẽ của giải tích hiện đại vào thế kỷ XIX.
