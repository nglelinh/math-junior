---
layout: thtt_article
title: "Định lí Pitago trong các nền văn minh cổ đại"
slug: "06-dinh-li-pitago-trong-cac-nen-van-minh-co-dai"
section: "Lịch sử Toán học"
author: "Ngô Việt Trung"
issue: 206
month: "8"
year: 1994
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/206/06-dinh-li-pitago-trong-cac-nen-van-minh-co-dai/
---

Định lí Pytago nói rằng nếu $a, b, c$ là các cạnh bên và cạnh huyền của một tam giác vuông thì ta có

$$a^2 + b^2 = c^2.$$

Tên của định lí là tên của nhà triết học và toán học Hy Lạp Pitago sống khoảng 500 năm trước công nguyên. Đây là một trong những kết quả quan trọng nhất trong lịch sử phát triển toán học. Sau này người ta phát hiện ra rằng định lí Pytago đã được biết đến trước đó từ lâu trong các nền văn minh cổ đại trên toàn thế giới.

### Nền văn minh Babilon cổ đại

Người ta đã tìm thấy một bảng đất sét nung của nền văn minh Babilon hơn một nghìn năm trước Pitago trong đó có vẽ một hình vuông có cạnh cho trước và bên cạnh đó là hai con số khác. Một số là số gần đúng của $\sqrt{2}$ và số kia bằng tích của số đầu và cạnh hình vuông. Theo định lí Pitago thì đây chính là độ dài đường chéo hình vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-13-pitago-duong-cheo-hinh-vuong.svg' | relative_url }}" alt="Hình vuông cạnh a có đường chéo b = a căn 2">
  <figcaption>Đường chéo hình vuông $b = a\sqrt{2}$ trên bảng đất sét Babilon</figcaption>
</figure>

Bài toán sau đây tìm thấy trên một bảng đất sét nung khác của thời Babilon cổ đại cho ta thấy những người Babilon đã biết ứng dụng định lí Pitago để giải các vấn đề hình học.

**Bài toán:** *Tính bán kính đường tròn ngoại tiếp một tam giác có các cạnh là $50, 50, 60$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-11-pitago-babylon-ngoai-tiep.svg' | relative_url }}" alt="Tam giác cân 50-50-60 nội tiếp đường tròn tâm O">
  <figcaption>Tam giác $ABC$ có các cạnh $50, 50, 60$ nội tiếp đường tròn $(O)$</figcaption>
</figure>

**Lời giải:** Ta có $AD^2 = AC^2 - DC^2$. Do $DC = BC : 2 = 30$, nên $AD = \sqrt{50^2 - 30^2} = 40$. Ta lại có:

$$OC^2 = DC^2 + (AD - OA)^2 = DC^2 + AD^2 - 2AD \cdot OC + OC^2.$$

Do đó

$$OC = \frac{DC^2 + AD^2}{2AD} = \frac{30^2 + 40^2}{2 \cdot 40} = \frac{125}{4}.$$

### Nền văn minh Ấn Độ cổ đại (Sulbasutras)

Trong những văn tự Ấn Độ cổ đại khoảng 1500 năm trước công nguyên có một phần quan trọng được gọi là *Sulbasutras* nói về việc đo đạc và thiết kế các đền thờ. Ở phần này có thể tìm thấy định lí Pitago dưới dạng: diện tích hình vuông có cạnh bằng cạnh huyền một tam giác vuông bằng tổng diện tích hai hình vuông có cạnh bằng hai cạnh bên của tam giác vuông đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-12-pitago-ba-hinh-vuong.svg' | relative_url }}" alt="Ba hình vuông dựng trên ba cạnh tam giác vuông có diện tích a^2, b^2 và c^2 = a^2 + b^2">
  <figcaption>Biểu diễn hình học $c^2 = a^2 + b^2$ trong Sulbasutras</figcaption>
</figure>

Phần *Sulbasutras* cũng có những chỉ dẫn về việc dựng các hình trong đó có dùng đến định lí Pitago như việc giải bài toán sau.

**Bài toán:** *Dựng một hình vuông có diện tích bằng diện tích một hình chữ nhật cho trước.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-14-pitago-sulbasutras.svg' | relative_url }}" alt="Cách dựng hình vuông có diện tích bằng hình chữ nhật ABCD trong Sulbasutras">
  <figcaption>Dựng hình vuông có diện tích bằng hình chữ nhật $ABCD$</figcaption>
</figure>

**Lời giải:** Cho hình chữ nhật $ABCD$. Ta vẽ hình vuông $ABKH$ trong $ABCD$. Sau đó xác định các trung điểm $E$ và $M$ của $DH$ và $CK$. Dựng hình vuông $AEFJ$ đi qua $M$. Lấy $J$ làm tâm vẽ một đường tròn có bán kính $JF$ cắt $BM$ ở $W$. Hình vuông có cạnh bằng $BW$ sẽ có diện tích bằng diện tích $ABCD$ vì theo định lí Pitago ta có:

$$BW^2 = JW^2 - BJ^2 = JF^2 - KM^2 = (JF - BJ)(JF + KM) = AB \cdot BC.$$

### Nền văn minh Trung Quốc cổ đại

Quyển sách toán cổ nhất của Trung Quốc được viết khoảng 500 năm trước công nguyên rất nổi tiếng vì có một chứng minh cho định lí Pitago. Cần lưu ý là quyển sách này thu thập những kiến thức toán học được lưu truyền từ những thời gian trước Pitago. Trong đó người ta tìm thấy hình vẽ sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-15-pitago-trung-quoc-chung-minh.svg' | relative_url }}" alt="Hình vẽ chứng minh định lí Pitago trong sách toán cổ Trung Quốc">
  <figcaption>Chứng minh định lí Pitago trong sách toán cổ Trung Quốc</figcaption>
</figure>

Lời diễn giải kèm theo có thể viết lại như sau:

$$c^2 = S_{IJKL} + S_{GHI} + S_{GLF} + S_{FKE} + S_{EJH} = S_{IJKL} + S_{AEJH} + S_{EBFK} = S_{AMIH} + S_{MBFL} = a^2 + b^2.$$

Đặc biệt người Trung Quốc cổ đại đã biết áp dụng định lí Pitago để giải nhiều bài toán thực tiễn như những bài toán sau đây.

**Bài toán:** *Từ đỉnh một cái cây có treo một cái dây thả xuống đất thì thừa một đoạn có độ dài là $d$. Nếu kéo căng dây ra thì đầu dây chạm đất ở một khoảng cách là $b$ so với gốc cây. Hãy tìm độ dài của dây.*

**Lời giải:** Nếu cây có độ dài $a$ thì bài toán là tính độ dài $c$ của cạnh huyền một tam giác vuông có cạnh bên là $a = c - d$ và $b$. Theo định lí Pitago ta có

$$(c - d)^2 + b^2 = c^2.$$

Từ đây suy ra

$$c = \frac{b^2 + d^2}{2d}.$$

**Bài toán:** *Có một cây tre có độ cao là $d$. Khi gãy ngọn tre chạm đất ở một khoảng cách là $b$ so với gốc tre. Hãy tìm độ cao chỗ cây tre gãy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/figures/fig-16-pitago-day-va-cay-tre.svg' | relative_url }}" alt="Minh họa hai bài toán thực tiễn của người Trung Quốc cổ đại: dây treo từ đỉnh cây và cây tre bị gãy">
  <figcaption>Minh họa bài toán dây treo từ đỉnh cây và bài toán cây tre bị gãy</figcaption>
</figure>

**Lời giải:** Ta phải tính cạnh $a$ của một tam giác vuông có cạnh bên là $b$ và cạnh huyền là $c = d - a$. Theo định lí Pitago ta có

$$a^2 + b^2 = (d - a)^2.$$

Từ đây suy ra

$$a = \frac{d^2 - b^2}{2d}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/206/photos/dinh-li-pitago-chim-cong.webp' | relative_url }}" alt="Hình minh họa trang trí mục Lịch sử Toán học">
</figure>
