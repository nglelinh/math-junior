---
layout: thtt_article
title: "Mật mã hình vuông & Giải đáp bài «Những vòng tròn kì ảo»"
slug: "01-toan-hoc-muon-mau-mat-ma-hinh-vuong"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 285
month: "03"
year: 2001
magazine_pages: "Bìa 2, 3"
pages: "Bìa 2, 3"
lang: vi
permalink: /thtt/285/01-toan-hoc-muon-mau-mat-ma-hinh-vuong/
---

## Mật mã hình vuông

Nhân ngày 8-3 một bạn trai gửi cho bạn gái thân yêu một bức thư nhưng không muốn người khác đọc được thư nên đã sử dụng *mật mã* để chuyển thành bức thư ở hình vuông $ABCD$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-01-hinh1-bang-chu.svg' | relative_url }}" alt="Hình 1 — Bảng chữ 8×8 ABCD">
  <figcaption>Hình 1</figcaption>
</figure>

Để đọc thư này bạn gái cần biết *khóa mật mã* ghi trên tờ giấy hình vuông $MNPQ$ (Hình 2). Hãy cắt bỏ các ô màu hồng (tô đậm), đặt $MNPQ$ trùng với $ABCD$ rồi đọc chữ ở các ô trống từ hàng trên xuống hàng dưới. Làm tương tự như thế khi cho $QMNP$, $PQMN$, $NPQM$ lần lượt trùng với $ABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-02-hinh2-khoa-mat-ma.svg' | relative_url }}" alt="Hình 2 — Khóa mật mã hình vuông MNPQ">
  <figcaption>Hình 2</figcaption>
</figure>

Ta hãy *số hóa* khóa mật mã. Ở hàng 1 của $MNPQ$ ô trắng ghi số $0$, ô tô màu ghi số $1$ theo thứ tự được $01010010$. Coi số này viết trong *hệ nhị phân* ta có:
$$0\cdot 2^7 + 1\cdot 2^6 + 0\cdot 2^5 + 1\cdot 2^4 + 0\cdot 2^3 + 0\cdot 2^2 + 1\cdot 2 + 0 = 64 + 16 + 2 = 82$$
viết trong hệ thập phân. Làm tương tự, ta có 8 số viết theo 8 hàng từ trên xuống dưới của $MNPQ$ là:
$$82 - 36 - 136 - 80 - 33 - 32 - 10 - 132.$$

Thay cho hình $MNPQ$ bạn trai chỉ cần gửi cho bạn gái *khóa mật mã* gồm 8 số này.

Để *giải mã* bạn gái đổi cách viết các số trong hệ thập phân sang hệ nhị phân rồi vẽ hình vuông $MNPQ$.

*Cách đổi số từ hệ thập phân sang hệ nhị phân:* Chia số (trong hệ thập phân) liên tiếp cho $2$ đến khi được thương bằng $0$, lấy các số dư theo thứ tự rồi viết chúng thành hàng ngang từ phải sang trái.

Nếu bức thư gần đến $64$ chữ thì viết thêm các chữ $a, b, c, \dots$, nếu nhiều hơn thì dùng hình vuông kích thước lớn hơn.

Rất khó đọc được thư nếu không biết khóa mật mã 8 số vì với hình vuông kích thước $8 \times 8$ ô có $4^{16} = 4\,294\,967\,296$ khóa mật mã khác nhau.

### Dành cho bạn đọc

1. Hãy viết nội dung thư của bạn trai gửi cho bạn gái.
2. Chỉ ra phương pháp chọn một khóa mật mã theo ý mình (để khi quay hình vuông thì ở mỗi ô chỉ viết đúng một chữ).

*Tặng phẩm đang chờ các bạn có lời giải tốt.*

## Giải đáp bài: Những vòng tròn kì ảo

Ta *chỉ tính* các bộ 8 số mà các số sắp xếp *liên tiếp* nhau:

- Có $8$ bộ số nằm trên bán kính đường tròn lớn.
- Có $8$ bộ số nằm trên các đường tròn đồng tâm với tâm $Q$ nằm giữa hình (Hình 3).
- Có $5 \times 4$ bộ số nằm trên các đường tròn đồng tâm với tâm là $A, B, C, D$ (Hình 3).
- Có $5 \times 2$ bộ số nằm trên các hình gồm $2$ cung tròn có chung đầu mút như Hình 4, 5.
- Có $5 \times 2$ bộ số nằm trên các hình gồm $2$ cung tròn có chung đầu mút như Hình 6, 7.

Bạn có thể tạo ra những vòng tròn kì ảo mới bằng cách bớt đi cùng một số ở mỗi số đã cho.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/285/figures/fig-03-nhung-vong-tron-ki-ao.svg' | relative_url }}" alt="Hình 3 đến Hình 7 — Các đường tròn và cung tròn trong Những vòng tròn kì ảo">
  <figcaption>Hình 3, Hình 4, Hình 5, Hình 6, Hình 7</figcaption>
</figure>

**Xin trao tặng phẩm cho các bạn:**

1. *Lương Tiến Dũng*, 11A, THPT NK Ngô Sĩ Liên, Bắc Giang.
2. *Đào Minh Lâm*, 12E, THPT Như Thanh, Thanh Hóa.
3. *Vũ Thị Hương*, 32 phố Phạm Ngũ Lão, thị trấn Ân Thi, Hưng Yên.
4. Một bạn làm rất tốt nhưng quên ghi tên. Bạn hãy mô tả lại bài giải của bạn với những đặc điểm riêng và gửi địa chỉ về Tòa soạn.

*PHI PHI*
