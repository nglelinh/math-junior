---
layout: thtt_article
title: "Xác suất và việc khám chữa bệnh"
slug: "08-xac-suat-va-viec-kham-chua-benh"
section: "Toán học và đời sống"
author: "Đặng Hùng Thắng (GV ĐHKHTN, ĐHQG Hà Nội)"
issue: 436
month: "10"
year: 2013
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/436/08-xac-suat-va-viec-kham-chua-benh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/photos/header-doisong.webp' | relative_url }}" alt="Toán học và Đời sống">
</figure>

Vào năm 1651 nhà Toán học Pháp Pascal (1623–1662) nhận được một bức thư của nhà quý tộc Pháp máu mê cờ bạc, công tước De Mére, nhờ ông giải đáp một số vấn đề rắc rối nảy sinh trong các trò chơi cờ bạc. Pascal đã "toán học hóa" các vấn đề này và viết thư trao đổi với một nhà toán học lớn khác là Fermat (1601–1665). Những cuộc trao đổi đó đã khai sinh ra Lí thuyết xác suất. Nhà Toán học Pháp Laplace (1749–1827) ở thế kỉ XIX đã tiên đoán rằng: *"Môn khoa học này hứa hẹn trở thành một trong những đối tượng quan trọng nhất của tri thức nhân loại. Rất nhiều những vấn đề quan trọng nhất của đời sống thực tế thuộc về những bài toán của Lí thuyết xác suất."*

Ngày nay Lí thuyết xác suất đã trở thành một ngành toán học quan trọng cả về phương diện lí thuyết và ứng dụng. Nó là công cụ không thể thiếu được mỗi khi ta nói đến dự báo, bảo hiểm; mỗi khi cần đánh giá các cơ may, các nguy cơ, rủi ro. Hiện nay ở hầu hết các nước trên thế giới, Xác suất đã được đưa vào giảng dạy ở bậc trung học phổ thông và là môn cơ sở bắt buộc của nhiều ngành ở bậc Đại học.

Một trong những sự thay đổi lớn về chương trình Toán ở THPT trong lần thay sách giáo khoa này là việc đưa vào giảng dạy một số kiến thức cơ bản về Xác suất. Đây là lần đầu tiên ở nước ta Xác suất được chính thức đưa vào dạy ở cấp THPT.

Trong bài viết này chúng tôi giới thiệu một ứng dụng của Xác suất trong vấn đề khám chữa bệnh.

Thực tế cho thấy một triệu chứng xuất hiện thường không tương ứng duy nhất với một bệnh mà có thể có một số bệnh cùng có triệu chứng đó (nếu có tương ứng duy nhất thì việc chẩn đoán bệnh là quá dễ).

Thống kê nhiều năm cho thấy, khi một người có triệu chứng $X$ thì người đó có khả năng mắc một trong các bệnh $A, B, C$ với xác suất tương ứng là $0,7; \; 0,2; \; 0,1$.

Có ba loại thuốc $\alpha, \beta, \gamma$ đang lưu hành trên thị trường để chữa triệu chứng $X$:

- **Sử dụng thuốc $\alpha$:** Với người mắc bệnh $A$ thì xác suất chữa khỏi là $0,6$; với người mắc bệnh $B$ thì chắc chắn khỏi ($1$) và với người mắc bệnh $C$ thì xác suất chữa khỏi là $0,4$.
- **Sử dụng thuốc $\beta$:** Với người mắc bệnh $A$ thì xác suất chữa khỏi là $0,65$; với người mắc bệnh $B$ thì xác suất chữa khỏi là $0,5$ và với người mắc bệnh $C$ thì xác suất chữa khỏi là $0,9$.
- **Sử dụng thuốc $\gamma$:** Với người mắc bệnh $A$ thì xác suất chữa khỏi là $0,75$; với người mắc bệnh $B$ thì xác suất chữa khỏi là $0,2$ và với người mắc bệnh $C$ thì xác suất chữa khỏi là $0,5$.

Giả sử ông *An* đi khám bệnh thấy có triệu chứng $X$. Để cẩn thận ông *An* đến hai phòng khám: phòng khám của bác sĩ *Bình* và phòng khám của bác sĩ *Cường*.

### a) Tại phòng khám bác sĩ Bình

Bác sĩ *Bình* suy luận như sau: Ông *An* có khả năng mắc một trong ba bệnh $A, B, C$ với các xác suất tương ứng là $0,7; \; 0,2$ và $0,1$. Khả năng ông *An* mắc bệnh $A$ là cao nhất. Mặt khác, khi mắc bệnh $A$ thì xác suất chữa khỏi khi dùng thuốc $\alpha, \beta, \gamma$ tương ứng là $0,6; \; 0,65$ và $0,75$.

Vì ông *An* có xác suất mắc bệnh $A$ lớn nhất và nếu mắc bệnh $A$ thì dùng thuốc $\gamma$ có xác suất chữa khỏi bệnh cao nhất nên bác sĩ *Bình* kê đơn cho ông *An*: **Uống thuốc $\gamma$**.

### b) Tại phòng khám bác sĩ Cường

Bác sĩ *Cường* vốn xuất thân từ dân chuyên toán nên tiếp cận vấn đề một cách toán học như sau:

Gọi $K$ là biến cố: *"Ông An khỏi bệnh"*. Kí hiệu $P_\alpha(K), P_\beta(K)$ và $P_\gamma(K)$ tương ứng là xác suất khỏi bệnh của ông *An* khi dùng các thuốc $\alpha, \beta, \gamma$. Bây giờ cần tính các xác suất này và từ đó chỉ định cho ông *An* uống thuốc nào có xác suất chữa khỏi bệnh cao nhất.

#### 1) Tính $P_\alpha(K)$

Gọi $A, B, C$ lần lượt là các biến cố ông *An* mắc bệnh $A, B, C$. Ta có $K = KA \cup KB \cup KC$. Theo công thức cộng xác suất:

$$P_\alpha(K) = P_\alpha(KA) + P_\alpha(KB) + P_\alpha(KC).$$

Vì các biến cố $K$ và $A$ không chắc độc lập, ta dùng công thức nhân xác suất tổng quát: với hai biến cố $A$ và $B$ bất kì thì

$$P(AB) = P(B)P(A \mid B),$$

trong đó $P(A \mid B)$ là xác suất xảy ra biến cố $A$ biết rằng biến cố $B$ đã xảy ra.

Áp dụng công thức trên ta có:

- $P_\alpha(KA) = P_\alpha(A) \cdot P_\alpha(K \mid A) = (0,7)(0,6) = 0,42$;
- $P_\alpha(KB) = P_\alpha(B) \cdot P_\alpha(K \mid B) = (0,2) \cdot 1 = 0,2$;
- $P_\alpha(KC) = P_\alpha(C) \cdot P_\alpha(K \mid C) = (0,1)(0,4) = 0,04$.

Do đó $P_\alpha(K) = 0,42 + 0,2 + 0,04 = 0,66$.

#### 2) Tính $P_\beta(K)$

- $P_\beta(KA) = (0,7)(0,65) = 0,455$;
- $P_\beta(KB) = (0,2)(0,5) = 0,1$;
- $P_\beta(KC) = (0,1)(0,9) = 0,09$.

Do đó $P_\beta(K) = 0,455 + 0,1 + 0,09 = 0,645$.

#### 3) Tính $P_\gamma(K)$

- $P_\gamma(KA) = (0,7)(0,75) = 0,525$;
- $P_\gamma(KB) = (0,2)(0,2) = 0,04$;
- $P_\gamma(KC) = (0,1)(0,5) = 0,05$.

Do đó $P_\gamma(K) = 0,525 + 0,04 + 0,05 = 0,615$.

Như vậy xác suất chữa khỏi triệu chứng $X$ khi dùng các thuốc $\alpha, \beta, \gamma$ tương ứng là $0,66$; $0,645$ và $0,615$. Xác suất cao nhất thuộc về thuốc $\alpha$.

Từ đó bác sĩ *Cường* kê đơn cho ông *An* **uống thuốc $\alpha$**.

Ông *An* rất bối rối, biết theo bác sĩ nào bây giờ? Bạn có thể cho ông *An* một lời khuyên được không?
