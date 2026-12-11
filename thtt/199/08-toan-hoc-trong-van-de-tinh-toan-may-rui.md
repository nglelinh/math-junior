---
layout: thtt_article
title: "Toán học trong vấn đề tính toán may rủi"
slug: "08-toan-hoc-trong-van-de-tinh-toan-may-rui"
section: "Toán học và đời sống"
author: "Đặng Hùng Thắng"
issue: 199
month: "1"
year: 1994
magazine_pages: "14"
pages: "14"
lang: vi
permalink: /thtt/199/08-toan-hoc-trong-van-de-tinh-toan-may-rui/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và đời sống">
</figure>

Trong phần lớn các hoạt động của mình con người thường phải đối mặt với những tình huống không thể dự đoán trước một cách chính xác. Nhưng nhân tố ngẫu nhiên may rủi đã góp phần không nhỏ tạo ra niềm hạnh phúc và nỗi bất hạnh của cuộc đời. Khi phải hành động, phải ra quyết định trong những tình huống không chắc chắn đó, người thông minh cần phải biết tính toán xem phần may, phần rủi là bao nhiêu, phần thắng phần thua là bao nhiêu. Có một bộ môn toán học giúp ta tính toán các phần may rủi đó một cách khoa học. Bộ môn đó có tên gọi là **LÍ THUYẾT XÁC SUẤT**. Ngày nay lí thuyết xác suất đã trở thành một lĩnh vực quan trọng được ứng dụng trong hầu hết các ngành khoa học. Ở đa số các nước trên thế giới học sinh phổ thông đã được làm quen với những phần đơn giản của bộ môn toán học này.

Để có một ý niệm về việc tính toán may rủi, chúng ta hãy cùng nhau đến một điểm "Vui chơi có thưởng", tại đó đang có một trò chơi như sau. Người chủ trì đặt $3$ bánh xe quay giống hệt nhau, mỗi bánh xe được chia làm $6$ phần bằng nhau đánh số từ $1$ đến $6$. Ở tâm bánh xe có gắn một mũi tên (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-13-banh-xe-may-rui.svg' | relative_url }}" alt="Bánh xe chia 6 phần đánh số từ 1 đến 6 với mũi tên ở tâm">
  <figcaption>Bánh xe quay đánh số từ $1$ đến $6$</figcaption>
</figure>

Người chơi đặt tiền cược vào một trong $6$ số. Sau đó $3$ bánh xe bắt đầu quay; khi dừng lại, nếu $i$ bánh xe ($1 \le i \le 3$) có mũi tên chỉ vào số được chọn thì người chơi được nhận $i$ lần số tiền đặt đồng thời được hoàn trả lại số tiền đặt. Trong trường hợp ngược lại, người chơi mất số tiền đặt.

Trò chơi hấp dẫn nhiều người vì xem ra có vẻ dễ ăn. Nhưng thực ra, cũng như mọi trò chơi cờ bạc khác, người chủ trò bao giờ cũng có lợi. Ta hãy thử tính xem trong trò chơi này trung bình một ván người chủ trò thu được bao nhiêu.

Mỗi kết quả quay $3$ bánh xe là một bộ $3$ số $(a, b, c)$, trong đó $a, b, c$ là số mà mũi tên của bánh xe thứ nhất, nhì, ba chỉ. Cả thảy có $6^3 = 216$ kết quả có thể. Ta chia chúng làm ba nhóm:

- **Nhóm 1** gồm các kết quả $(a, b, c)$ trong đó $a, b, c$ khác nhau đôi một. Nhóm này có $6 \cdot 5 \cdot 4 = 120$ phần tử.
- **Nhóm 2** gồm các kết quả $(a, b, c)$ trong đó $a = b = c$. Nhóm này có $6$ phần tử.
- **Nhóm 3** là các kết quả còn lại, tức là các kết quả trong đó có đúng hai số giống nhau. Nhóm này gồm $216 - 120 - 6 = 90$ phần tử.

Giả sử người chơi đặt cọc $x$ đồng vào số $1$.

- Với các kết quả thuộc nhóm $1$, người chủ trò sẽ mất $x$ đồng trong $60$ trường hợp (đó là khi kết quả là $(1, b, c)$, $(a, 1, c)$, $(a, b, 1)$) và được $x$ đồng trong $60$ trường hợp còn lại. Như vậy thu hoạch của người chủ trò bằng $0$.
- Với các kết quả thuộc nhóm $2$, người chủ trò sẽ được $x$ đồng trong $5$ trường hợp và mất $3x$ đồng trong trường hợp duy nhất là $(1, 1, 1)$. Vậy trung bình người chủ trò được:
  $$\frac{5x - 3x}{6} = \frac{x}{3}.$$
- Với các kết quả thuộc nhóm $3$, người chủ trò sẽ mất $2x$ đồng trong $15$ trường hợp dạng $(1, 1, a), (1, a, 1), (a, 1, 1)$, mất $x$ đồng trong $15$ trường hợp dạng $(1, a, a), (a, 1, a), (a, a, 1)$ và được $x$ đồng trong $60$ trường hợp còn lại. Vậy trung bình người chủ trò thu được:
  $$\frac{60x - 15x - 15 \cdot 2x}{90} = \frac{x}{6}.$$

Vì nhóm $1$, nhóm $2$ và nhóm $3$ tương ứng có $120$, $6$ và $90$ phần tử nên thu hoạch trung bình trong một ván của người chủ trò sẽ là:
$$\frac{0 \cdot 120 + \dfrac{x}{3} \cdot 6 + \dfrac{x}{6} \cdot 90}{216} = \frac{17x}{216} \approx 0{,}079x.$$

Như vậy trung bình mỗi ván người chủ trò thu về khoảng $8\%$ số tiền mà người chơi đặt cược.

Như vậy nếu một ngày có $100$ lượt người chơi, một tháng $3000$ lượt người chơi với mỗi ván đặt cược $1$ nghìn thì người chủ trò sẽ kiếm được khoảng $240\,000\text{đ}$ trong tháng đó. Nếu người nào máu me cờ bạc chơi $3000$ ván trong $1$ tháng thì trung bình anh ta mất $240\,000\text{đ}$ trong tháng.
