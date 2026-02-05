import re
import json
from typing import Dict, List, Set, Tuple
from dataclasses import dataclass, field
from collections import defaultdict

@dataclass
class MathEntity:
    """Thực thể toán học cơ bản"""
    type: str  # point, line, angle, triangle, circle
    name: str
    properties: Dict = field(default_factory=dict)
    relations: List[str] = field(default_factory=list)
    confidence: float = 1.0

class MathContextEngine:
    """
    CORE - Bộ não phân tích ngữ cảnh toán học
    """
    
    def __init__(self):
        # Kiến thức toán học cơ bản
        self.math_knowledge = self._load_math_knowledge()
        
        # Đồ thị quan hệ giữa các thực thể
        self.relation_graph = defaultdict(set)
        
        # Ngữ cảnh hiện tại
        self.context_stack = []
        
    def _load_math_knowledge(self) -> Dict:
        """Tải kiến thức toán học cơ bản"""
        return {
            "geometry_patterns": {
                "angle_bisector": r"tia phân giác của góc ([A-Z]{3})",
                "right_angle": r"góc vuông ([A-Z]{3})",
                "perpendicular": r"vuông góc với",
                "parallel": r"song song với",
                "tangent": r"tiếp tuyến của đường tròn",
                "chord": r"dây cung"
            },
            "theorems": {
                "pythagorean": ["tam giác vuông", "bình phương cạnh huyền"],
                "thales": ["đường trung bình", "tỉ lệ"],
                "menelaus": ["thẳng hàng", "tỉ số"],
                "ceva": ["đồng quy", "tỉ số"]
            },
            "common_structures": {
                "triangle": ["ABC", "ABD", "ACD", "BCD"],
                "quadrilateral": ["ABCD", "ABCE", "ABDE"],
                "circle": ["(O)", "(I)", "(S)"]
            }
        }
    
    def analyze_problem_structure(self, text: str) -> Dict:
        """
        Phân tích cấu trúc bài toán từ văn bản
        """
        # Bước 1: Trích xuất thực thể
        entities = self._extract_entities(text)
        
        # Bước 2: Nhận diện quan hệ
        relations = self._extract_relations(text, entities)
        
        # Bước 3: Xây dựng đồ thị logic
        logic_graph = self._build_logic_graph(entities, relations)
        
        # Bước 4: Suy diễn ngữ cảnh ẩn
        inferred_context = self._infer_hidden_context(logic_graph, text)
        
        return {
            "entities": entities,
            "relations": relations,
            "logic_graph": logic_graph,
            "inferred_context": inferred_context,
            "problem_type": self._classify_problem_type(entities, relations)
        }
    
    def _extract_entities(self, text: str) -> List[MathEntity]:
        """Trích xuất các thực thể toán học từ văn bản"""
        entities = []
        
        # 1. Điểm (các chữ cái in hoa đơn lẻ)
        points = re.findall(r'\b([A-Z])\b', text)
        for point in set(points):
            entities.append(MathEntity(type="point", name=point))
        
        # 2. Góc (3 chữ cái liền nhau)
        angles = re.findall(r'\b([A-Z]{3})\b', text)
        for angle in set(angles):
            # Kiểm tra tính hợp lệ: 3 điểm khác nhau
            if len(set(angle)) == 3:
                entities.append(MathEntity(
                    type="angle", 
                    name=angle,
                    properties={"vertices": list(angle)}
                ))
        
        # 3. Tam giác (có chữ "tam giác" hoặc "△")
        triangle_pattern = r'(?:tam giác|△)\s*([A-Z]{3})'
        triangles = re.findall(triangle_pattern, text, re.IGNORECASE)
        for triangle in triangles:
            if len(set(triangle)) == 3:
                entities.append(MathEntity(
                    type="triangle",
                    name=triangle,
                    properties={"vertices": list(triangle)}
                ))
        
        # 4. Đường tròn
        circle_pattern = r'\((?:O|I|S)\)|đường tròn\s*\(?([A-Z])\)?'
        circles = re.findall(circle_pattern, text, re.IGNORECASE)
        for circle in circles:
            center = circle if circle else "O"
            entities.append(MathEntity(
                type="circle",
                name=f"({center})",
                properties={"center": center}
            ))
        
        return entities
    
    def _extract_relations(self, text: str, entities: List[MathEntity]) -> List[Dict]:
        """Trích xuất quan hệ giữa các thực thể"""
        relations = []
        
        # Mẫu quan hệ với điểm trung gian
        relation_patterns = [
            (r"([A-Z]) là trung điểm của ([A-Z]{2})", "midpoint"),
            (r"([A-Z]) thuộc ([A-Z]{2})", "lies_on"),
            (r"([A-Z]{2}) = ([A-Z]{2})", "equal_length"),
            (r"góc ([A-Z]{3}) = (\d+)°", "angle_measure"),
            (r"([A-Z]{2}) \|\| ([A-Z]{2})", "parallel"),
            (r"([A-Z]{2}) ⊥ ([A-Z]{2})", "perpendicular"),
        ]
        
        for pattern, rel_type in relation_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match) == 2:
                    relations.append({
                        "type": rel_type,
                        "from": match[0],
                        "to": match[1],
                        "text": match
                    })
        
        # Quan hệ phân giác
        bisector_matches = re.findall(r"phân giác của góc ([A-Z]{3})", text)
        for angle in bisector_matches:
            relations.append({
                "type": "angle_bisector",
                "from": angle,
                "to": f"bisector_of_{angle}",
                "text": f"phân giác của góc {angle}"
            })
        
        return relations
    
    def _build_logic_graph(self, entities: List[MathEntity], relations: List[Dict]) -> Dict:
        """Xây dựng đồ thị logic của bài toán"""
        graph = {
            "nodes": {},
            "edges": [],
            "clusters": []
        }
        
        # Thêm nút
        for entity in entities:
            graph["nodes"][entity.name] = {
                "type": entity.type,
                "properties": entity.properties,
                "relations": []
            }
        
        # Thêm cạnh
        for rel in relations:
            graph["edges"].append(rel)
            
            # Cập nhật quan hệ trong nút
            if rel["from"] in graph["nodes"]:
                graph["nodes"][rel["from"]]["relations"].append({
                    "type": rel["type"],
                    "to": rel["to"]
                })
        
        # Phân cụm theo loại
        clusters = defaultdict(list)
        for name, data in graph["nodes"].items():
            clusters[data["type"]].append(name)
        
        graph["clusters"] = dict(clusters)
        
        return graph
    
    def _infer_hidden_context(self, graph: Dict, text: str) -> Dict:
        """Suy diễn ngữ cảnh ẩn từ thông tin hiện có"""
        inferences = []
        
        # 1. Suy diễn tam giác từ 3 điểm
        points = graph["clusters"].get("point", [])
        if len(points) >= 3:
            # Tìm các bộ 3 điểm không thẳng hàng (giả sử)
            from itertools import combinations
            for combo in combinations(points, 3):
                triangle_name = ''.join(combo)
                # Kiểm tra xem tam giác đã được đề cập chưa
                if triangle_name not in graph["nodes"]:
                    inferences.append({
                        "type": "inferred_triangle",
                        "entity": triangle_name,
                        "confidence": 0.7,
                        "reason": f"Có 3 điểm {combo} có thể tạo thành tam giác"
                    })
        
        # 2. Suy diễn đường thẳng từ 2 điểm
        for i in range(len(points)):
            for j in range(i+1, len(points)):
                line_name = points[i] + points[j]
                if line_name not in graph["nodes"]:
                    inferences.append({
                        "type": "inferred_line",
                        "entity": line_name,
                        "confidence": 0.9,
                        "reason": f"Đoạn thẳng nối {points[i]} và {points[j]}"
                    })
        
        # 3. Suy diễn tính chất từ từ khóa
        keywords = {
            "hình vuông": ["tất cả các góc vuông", "các cạnh bằng nhau"],
            "hình chữ nhật": ["các góc vuông", "các cạnh đối bằng nhau"],
            "hình thang": ["một cặp cạnh song song"],
            "đường tròn ngoại tiếp": ["đi qua tất cả các đỉnh"],
        }
        
        for keyword, properties in keywords.items():
            if keyword in text.lower():
                for prop in properties:
                    inferences.append({
                        "type": "inferred_property",
                        "property": prop,
                        "confidence": 0.8,
                        "reason": f"Có từ khóa '{keyword}'"
                    })
        
        return {
            "inferences": inferences,
            "total_inferred": len(inferences)
        }
    
    def _classify_problem_type(self, entities: List[MathEntity], relations: List[Dict]) -> str:
        """Phân loại bài toán"""
        entity_types = [e.type for e in entities]
        relation_types = [r["type"] for r in relations]
        
        # Đếm số lượng mỗi loại
        counts = {}
        for etype in entity_types:
            counts[etype] = counts.get(etype, 0) + 1
        
        # Logic phân loại
        if counts.get("circle", 0) > 0:
            if "tangent" in str(relations).lower():
                return "circle_tangent_problem"
            return "circle_geometry"
        elif counts.get("triangle", 0) >= 2:
            return "triangle_comparison"
        elif counts.get("angle", 0) > 3:
            return "angle_chasing"
        elif "parallel" in relation_types or "perpendicular" in relation_types:
            return "parallel_perpendicular_problem"
        else:
            return "general_geometry"
    
    def get_context_for_correction(self, text: str, ocr_output: str) -> Dict:
        """
        Chuẩn bị ngữ cảnh để sửa lỗi OCR
        """
        analysis = self.analyze_problem_structure(text)
        
        # Tập hợp các thực thể hợp lệ
        valid_entities = set()
        for entity in analysis["entities"]:
            valid_entities.add(entity.name)
        
        # Tập hợp các mẫu hợp lệ
        valid_patterns = set()
        for rel in analysis["relations"]:
            valid_patterns.add(rel["from"])
            valid_patterns.add(rel["to"])
        
        # Điểm hợp lệ
        valid_points = set()
        for point in analysis["entities"]:
            if point.type == "point":
                valid_points.add(point.name)
        
        return {
            "valid_points": list(valid_points),
            "valid_entities": list(valid_entities),
            "valid_patterns": list(valid_patterns),
            "problem_type": analysis["problem_type"],
            "logic_constraints": self._extract_logic_constraints(analysis)
        }
    
    def _extract_logic_constraints(self, analysis: Dict) -> List[str]:
        """Trích xuất các ràng buộc logic từ phân tích"""
        constraints = []
        
        # Ràng buộc về điểm
        points = analysis["logic_graph"]["clusters"].get("point", [])
        if points:
            constraints.append(f"Các điểm hợp lệ: {', '.join(points)}")
        
        # Ràng buộc về góc
        angles = analysis["logic_graph"]["clusters"].get("angle", [])
        if angles:
            for angle in angles:
                if len(set(angle)) == 3:
                    constraints.append(f"Góc {angle} bao gồm các điểm: {angle[0]}, {angle[1]}, {angle[2]}")
        
        # Ràng buộc từ quan hệ
        for rel in analysis["relations"]:
            if rel["type"] == "parallel":
                constraints.append(f"{rel['from']} song song với {rel['to']}")
            elif rel["type"] == "perpendicular":
                constraints.append(f"{rel['from']} vuông góc với {rel['to']}")
        
        return constraints
