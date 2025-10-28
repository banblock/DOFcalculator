from yourdfpy import URDF
import os
class DOFCalculator3D :
    def getURDF(self, url):
        try:
            self.robot = URDF.load(url)
            return 0, {"message": "URDF 로드 성공"}
        except Exception as e:
            return -1, {"error": f"URDF 로드 실패: {e}"}
    
    def calculate(self):
        n, j = len(self.robot.link_map), len(self.robot.joint_map)
        f_j = self.getjoint_dof(self.robot.joint_map.values())

        grubler_dof = 6 * (n - j - 1) + f_j
    
        diagnostic_result = {
            "links": n,
            "joints": j,
            "sum_fi": f_j,
            "grubler_dof": grubler_dof,
            "warning": None
        }

        if grubler_dof < 0:
            print("이 메커니즘은 기구학적으로 **과구속(Over-constrained)**되었거나**특수한 기하학적 구속**을 가지고 있어 공식이 실패했습니다. **제어 DoF**를 최종 값으로 사용하십시오.")
        elif grubler_dof != f_j:
            print("모델이 폐루프를 포함하고 있으며, 실제 구동 가능한 DoF가 이론적 DoF와 다릅니다.")

        return diagnostic_result

    def getjoint_dof(self, joints):
        joint_dof_map = {
            'revolute': 1,
            'continuous': 1,
            'prismatic': 1,
            'planar': 3,
            'floating': 6,
            'fixed': 0
        }

        sum_f_j = 0
        for joint in joints:
            # if joint.mimic is not None:
            #     continue
            # joint_type = joint.joint_type
            # f_j = joint_dof_map.get(joint_type, 0)
            # sum_f_j += f_j
            if hasattr(joint, "mimic") and joint.mimic is not None:
                continue
            joint_type = getattr(joint, "type", None) or getattr(joint, "joint_type", None)
            # yourdfpy 문서상 Joint.type 속성 있음. :contentReference[oaicite:3]{index=3}
            f_j = joint_dof_map.get(joint_type, 0)
            sum_f_j += f_j

            
        return sum_f_j