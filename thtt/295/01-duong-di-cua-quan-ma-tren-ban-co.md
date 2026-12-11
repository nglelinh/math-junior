---
layout: thtt_article
title: "Đường đi của quân mã trên bàn cờ & Giải đáp: Tìm đường trong mê cung"
slug: "01-duong-di-cua-quan-ma-tren-ban-co"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 295
month: "01"
year: 2002
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/295/01-duong-di-cua-quan-ma-tren-ban-co/
---

## Đường đi của quân mã trên bàn cờ

Trên một bàn cờ kích thước $4 \times 2001$ ô vuông, một quân mã có thể đi mỗi bước từ ô vuông này đến ô vuông khác theo đường chéo của hình chữ nhật kích thước $2 \times 3$ ô (hoặc $3 \times 2$ ô) như Hình 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/figures/fig-01-ma-ban-co.svg' | relative_url }}" alt="Hình 1: Đường đi của quân mã trên bàn cờ">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc**

1) Hãy chỉ ra cách quân mã bước liên tiếp từ vị trí xuất phát được chọn đi qua tất cả các ô của bàn cờ, mỗi ô đúng một lần.

2) Câu trả lời trên có đúng với vị trí xuất phát khác không?

Tặng phẩm dành cho lời giải đầy đủ, giải thích rõ ràng.

## Giải đáp: Tìm đường trong mê cung

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/photo-01-me-cung-h2.webp' | relative_url }}" alt="Hình 2: Sơ đồ mê cung có 2 đường đi">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/photo-01-me-cung-h3.webp' | relative_url }}" alt="Hình 3: Mê cung có 1 đường đi từ điểm 1 đến điểm 2">
  <figcaption>Hình 3</figcaption>
</figure>

Trên Hình 2 có 2 đường đi (màu lam) từ ngoài vào bụi cây, chúng chỉ khác nhau ở đoạn đường đi từ $A$ đến $B$.

Trên Hình 3 chỉ có 1 đường đi (màu lam) từ điểm $1$ đến điểm $2$.

Để tìm được đường đi ngắn nhất cần thực hiện các *nguyên tắc chung* sau đây:

1. Không đi lặp lại đường đã đi qua.
2. Nếu gặp ngõ cụt thì bỏ đoạn đường từ ngõ cụt đến ngã ba, ngã tư, ..., đầu tiên.
3. Nếu có đường khép kín mà có 2 đường khác cùng gặp đường khép kín ở 1 điểm thì bỏ đường khép kín đó, còn nếu có 2 đường khác gặp đường khép kín ở 2 điểm phân biệt $A, B$ thì ta bỏ đoạn đường $AB$ dài hơn của đường khép kín.
4. Khi tìm được tất cả các đường đi đến đích cần so sánh để chọn ra đường đi ngắn nhất.

- **Nếu có sơ đồ mê cung** ta *tô màu các đoạn đường bỏ đi* theo các nguyên tắc 2 và 3 thì sơ đồ mê cung còn lại sẽ đơn giản hơn nhiều, từ đó dễ tìm ra đường đi tới đích.
- **Nếu không có sơ đồ mê cung**, tức là phải đi trong mê cung thực, cần phải đánh dấu các ngã rẽ (chẳng hạn dấu $+$ là đi được, dấu $-$ là loại bỏ) khi thực hiện các nguyên tắc trên. Trường hợp này rất có ích khi sử dụng *quy tắc tay trái*, tức là khi đi tay trái luôn chạm tường mê cung, quy tắc này giúp ta đi lần lượt hết các ngả đường.

Nhiều bạn tham gia giải bài này nhưng không giải thích hoặc chỉ đưa ra 1 đường đi ở Hình 2.

Các bạn sau có lời giải đầy đủ được nhận tặng phẩm:

1. Trần Bình Minh, 11A1, THPT chuyên Nguyễn Tất Thành, Yên Bái;
2. Nguyễn Huy Hùng, 9A, THCS Lập Thạch, Vĩnh Phúc;
3. Nguyễn Minh Đức, xóm 2 K8 thị trấn Thanh Chương, Nghệ An;
4. Trần Trung Kiên, 10 Toán, THPT chuyên Thái Nguyên.

**PHI PHI**
